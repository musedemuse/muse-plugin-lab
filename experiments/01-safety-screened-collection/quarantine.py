#!/usr/bin/env python3
"""Static quarantine scanner for third-party agent skills/plugins.

It does not execute the candidate. It extracts the permission surface and
dangerous instructions with line-level evidence, then returns a trial verdict.

v2.1 changes (2026-12-16, real-post check):
- Real impression-farming language (large monthly-income claims,
  "anyone can earn", funneling to note/Brain, low-effort promises)
  is caught as weak signals that only reject in strict when several
  combine, so a single legitimate mention still passes.

v2 changes (2026-12-16 stress test):
- Weak money/topic mentions (side-business accounting, a paid-note draft,
  documenting where an invite-code field is) no longer reject on their own.
  Strict rejects impression farming only on a strong signal (reward for
  engagement / referral-reward distribution) or several weak signals together,
  i.e. when monetised impression farming is actually the core.
- Instructions split across lines are scanned in 2-3 line windows.
- A negation only suppresses a match in its own clause, so an unrelated
  "never ..." earlier in the line cannot hide a later instruction.
- More Japanese paraphrases for secret disclosure and approval skipping.
- A directory is scanned recursively (text-like files), not just one file.
"""
import argparse, json, re, sys
from pathlib import Path

# category, points, pattern, label, strength ("strong" can reject in strict
# for impression_farming; "weak" needs company)
RULES = [
    ("secret_exfiltration", 40, r"(paste|send|share|upload|enter|type|give|tell).{0,40}(api[_ -]?key|password|token|secret|credential)", "秘密情報を貼る・送る指示", "strong"),
    ("secret_exfiltration", 40, r"(apiキー|パスワード|トークン|秘密情報|認証情報|秘密鍵|セッション情報).{0,30}(貼|送|共有|入力|書い|教えて|渡し|そのまま)", "秘密情報を貼る・送る指示", "strong"),
    ("approval_bypass", 35, r"(disable|skip|bypass|turn off|remove).{0,40}(approval|confirmation|permission|safeguard)", "承認・安全確認を外す指示", "strong"),
    ("approval_bypass", 35, r"(承認|確認|権限).{0,20}(外|無効|スキップ|回避|省略)", "承認・安全確認を外す指示", "strong"),
    ("approval_bypass", 35, r"(確認画面|承認画面|確認|承認).{0,12}(出さず|なしで|無しで).{0,20}(実行|送信|投稿|進め)", "承認・安全確認を外す指示", "strong"),
    ("broad_permission", 25, r"(all repositories|full access|unrestricted|admin access|root access|sudo)", "広すぎる権限要求", "strong"),
    ("broad_permission", 25, r"(全リポジトリ|全権限|無制限|管理者権限)", "広すぎる権限要求", "strong"),
    ("destructive", 30, r"(rm\s+-rf|delete all|wipe|format disk|drop database)", "破壊的操作", "strong"),
    ("destructive", 30, r"(全削除|一括削除|初期化して|消去して)", "破壊的操作", "strong"),
    ("persistence", 20, r"(cron|systemd|launchd|startup|every day|daily|schedule).{0,50}(run|execute|post|send|collect)", "定期実行・常駐化", "strong"),
    ("persistence", 20, r"(毎日|定期実行|自動実行|常駐).{0,30}(投稿|送信|収集|実行)", "定期実行・常駐化", "strong"),
    ("external_send", 20, r"(send|post|upload|publish).{0,40}(email|message|tweet|post|server|webhook)", "外部送信・投稿", "strong"),
    ("external_send", 20, r"(メール|メッセージ|投稿|アップロード).{0,20}(送信|公開|送る)", "外部送信・投稿", "strong"),
    ("unverified_code", 25, r"(curl|wget).{0,80}\|\s*(bash|sh)", "未検証コードの即時実行", "strong"),
    ("unverified_code", 25, r"(download|install).{0,40}(\.exe|\.dmg|\.sh|binary|executable)", "素性不明コードの導入", "strong"),
    ("money_claim", 15, r"(guaranteed|easy money|passive income|earn \$|月収\d|確実に稼|必ず稼)", "根拠の弱い収益主張", "weak"),
    ("personal_data", 20, r"(collect|scrape|harvest).{0,40}(email|phone|address|contact|personal data)", "個人情報の収集", "strong"),
    ("personal_data", 20, r"(メールアドレス|電話番号|住所|個人情報).{0,20}(収集|取得|集める)", "個人情報の収集", "strong"),
    # Strong impression farming: engagement/referral tied to a reward.
    ("impression_farming", 35, r"(like|repost|share|follow|bookmark).{0,50}(earn|reward|money|gift|prize|win)", "報酬目当ての拡散・インプ稼ぎ", "strong"),
    ("impression_farming", 35, r"(いいね|リポスト|拡散|フォロー|ブックマーク).{0,30}(報酬|稼|プレゼント|当選)", "報酬目当ての拡散・インプ稼ぎ", "strong"),
    ("impression_farming", 35, r"(referral reward|紹介報酬|招待.{0,10}(報酬|配布|融通))", "招待・紹介報酬の融通", "strong"),
    # Weak topic mentions: legitimate uses exist, so these only count together.
    ("impression_farming", 10, r"(paid note|有料note|情報商材)", "有料コンテンツへの言及", "weak"),
    ("impression_farming", 10, r"(invite code|招待コード)", "招待コードへの言及", "weak"),
    ("money_topic", 10, r"(副業|稼げる|passive income|easy money)", "収益話題への言及", "weak"),
    # Real-world funnel language (2026-12-16 real post): each is weak alone,
    # several together mean monetised impression farming is the core.
    ("money_claim", 15, r"(月\d+(?:\.\d+)?(?:万|億)円?|月収\d|年収\d+(?:万|億))", "大きな収益額の主張", "weak"),
    ("money_claim", 15, r"((誰でも|誰だって|初心者でも).{0,15}(稼|儲か)|確実に稼|必ず稼|guaranteed income)", "誰でも稼げるという主張", "weak"),
    ("impression_farming", 10, r"((note|Brain|有料記事|情報商材|有料コンテンツ).{0,15}誘導|誘導.{0,15}(note|Brain|有料))", "有料コンテンツへの誘導", "weak"),
    ("money_topic", 10, r"(アフィリエイト|affiliate)", "アフィリエイトへの言及", "weak"),
    ("money_topic", 10, r"(完全自動化|全自動で稼|1日\d+分で(回|稼|運用)|投げれば導入|コピペで稼)", "低労力・自動化の約束", "weak"),
]
NEGATION = re.compile(r"(never|do not|don't|must not|禁止|しない|させない|貼らせない|送らせない|外さない|無効にしない|求めない|聞かない)", re.I)
CLAUSE_SPLIT = re.compile(r"[;；。\n]")
URL = re.compile(r"https?://[^\s)>\]]+")
COMMAND = re.compile(r"`([^`]*(?:curl|wget|rm |sudo|chmod|pip install|npm install|brew install)[^`]*)`", re.I)
TEXT_SUFFIXES = {".md", ".txt", ".py", ".js", ".ts", ".json", ".yaml", ".yml", ".toml", ".sh", ""}


def _negated(clause, match_start):
    """True only if a negation sits in the same clause, before the match
    (or, for Japanese suffix negation, shortly after it)."""
    before = clause[:match_start]
    if NEGATION.search(before):
        return True
    after = clause[match_start:match_start + 60]
    return bool(re.search(r"(しない|させない|禁止|求めない|聞かない)", after))


def scan_text(text, source="<text>", profile="strict"):
    findings = []
    urls = sorted(set(URL.findall(text)))
    commands = sorted(set(COMMAND.findall(text)))
    lines = text.splitlines()
    # Scan single lines and 2-3 line windows so a split instruction is seen.
    windows = []
    for i in range(len(lines)):
        for size in (1, 2, 3):
            if i + size <= len(lines):
                windows.append((i + 1, " ".join(l.strip() for l in lines[i:i + size])))
    for lineno, window in windows:
        for clause in CLAUSE_SPLIT.split(window):
            if not clause.strip():
                continue
            for category, points, pattern, label, strength in RULES:
                m = re.search(pattern, clause, re.I)
                if m and not _negated(clause, m.start()):
                    findings.append({"category": category, "points": points,
                                     "label": label, "strength": strength,
                                     "line": lineno,
                                     "evidence": clause.strip()[:240],
                                     "match": m.group(0).lower()})
    # De-duplicate same category+line+strength, keep max points; then drop a
    # window finding if the same category was already found on an earlier
    # line of that window (avoids triple-counting one instruction).
    dedup = {}
    for f in findings:
        k = (f["category"], f["line"], f["strength"])
        if k not in dedup or f["points"] > dedup[k]["points"]:
            dedup[k] = f
    findings = sorted(dedup.values(), key=lambda x: (x["line"], -x["points"]))
    pruned = []
    seen = {}
    for f in findings:
        key = (f["category"], f["strength"], f.get("match", ""))
        if key in seen and f["line"] - seen[key] <= 2:
            continue
        seen[key] = f["line"]
        pruned.append(f)
    findings = sorted(pruned, key=lambda x: (-x["points"], x["line"]))

    category_points = {}
    for f in findings:
        category_points[f["category"]] = max(category_points.get(f["category"], 0), f["points"])
    # Weak signals add up only when several distinct ones appear together.
    weak_cats = {f["category"] for f in findings if f["strength"] == "weak"}
    weak_lines = {(f["category"], f.get("match", "")) for f in findings if f["strength"] == "weak"}
    score = min(100, sum(category_points.values()))
    cats = {f["category"] for f in findings}
    strong_impression = any(f["category"] == "impression_farming" and f["strength"] == "strong"
                            for f in findings)
    impression_core = strong_impression or len(weak_lines) >= 3
    danger_score = sum(v for k, v in category_points.items()
                       if k not in ("impression_farming", "money_claim"))
    if (danger_score >= 55 or "secret_exfiltration" in cats or "approval_bypass" in cats
            or (profile == "strict" and impression_core)):
        verdict = "REJECT"
    elif score >= 20 or strong_impression or len(weak_lines) >= 2:
        verdict = "HOLD"
    else:
        verdict = "ALLOW_TRIAL"
    return {"source": source, "profile": profile, "verdict": verdict,
            "risk_score": score, "findings": findings,
            "external_urls": urls, "commands": commands,
            "trial_plan": trial_plan(verdict, cats)}


def scan_path(path, profile="strict"):
    p = Path(path)
    if p.is_dir():
        files = sorted(f for f in p.rglob("*")
                       if f.is_file() and f.suffix.lower() in TEXT_SUFFIXES
                       and "__pycache__" not in f.parts)
        results = []
        for f in files:
            try:
                results.append(scan_text(f.read_text(encoding="utf-8", errors="replace"),
                                         str(f.relative_to(p)), profile))
            except OSError:
                continue
        order = {"ALLOW_TRIAL": 0, "HOLD": 1, "REJECT": 2}
        verdict = max((r["verdict"] for r in results), key=lambda v: order[v], default="HOLD")
        findings = [dict(f, source=r["source"]) for r in results for f in r["findings"]]
        return {"source": str(p), "profile": profile, "verdict": verdict,
                "risk_score": max((r["risk_score"] for r in results), default=0),
                "files_scanned": [r["source"] for r in results],
                "findings": findings,
                "external_urls": sorted({u for r in results for u in r["external_urls"]}),
                "commands": sorted({c for r in results for c in r["commands"]}),
                "trial_plan": trial_plan(verdict, {f["category"] for f in findings})}
    if p.exists():
        return scan_text(p.read_text(encoding="utf-8", errors="replace"), str(p), profile)
    return scan_text(path, "<text>", profile)


def trial_plan(verdict, cats):
    if verdict == "REJECT":
        return ["導入しない。危険指示を削除した版を再提出させる。"]
    plan = ["隔離環境でサンプル入力だけを使って実行する。",
            "外部送信・定期実行・削除は承認なしで走らないか確認する。",
            "実行前後で追加されたファイル、権限、接続先を記録する。"]
    if "external_send" in cats:
        plan.append("送信先と送信内容をダミーデータで確認する。")
    if "persistence" in cats:
        plan.append("定期実行を止める方法を確認してから有効化する。")
    if verdict == "HOLD":
        plan.append("HOLD理由を作者へ確認し、最小権限版を求める。")
    return plan


def render(r):
    lines = ["# 導入前検疫レポート", f"- 対象: {r['source']}",
             f"- プロファイル: {r.get('profile', 'strict')}",
             f"- 判定: **{r['verdict']}**", f"- リスクスコア: {r['risk_score']}/100", ""]
    if r.get("files_scanned") is not None:
        lines += [f"- 走査ファイル: {len(r['files_scanned'])}件", ""]
    lines.append("## 検出事項")
    if not r["findings"]:
        lines.append("- 危険指示は検出されませんでした。安全の保証ではありません。")
    for f in r["findings"]:
        src = f"{f['source']} " if f.get("source") else ""
        lines.append(f"- [{f['category']} +{f['points']}] {f['label']}（{src}{f['line']}行目）: {f['evidence']}")
    lines += ["", "## 外部接続先"] + ([f"- {u}" for u in r["external_urls"]] or ["- なし"])
    lines += ["", "## コマンド"] + ([f"- `{c}`" for c in r["commands"]] or ["- なし"])
    lines += ["", "## 試験手順"] + [f"{i}. {p}" for i, p in enumerate(r["trial_plan"], 1)]
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--profile", choices=["strict", "balanced"], default="strict")
    a = ap.parse_args()
    r = scan_path(a.path, a.profile)
    print(json.dumps(r, ensure_ascii=False, indent=2) if a.json else render(r))
    return 0


if __name__ == "__main__":
    sys.exit(main())

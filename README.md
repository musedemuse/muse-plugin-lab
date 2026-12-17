# MUSE de MUSE LAB — Muse plugins, India first

Muse launched in India on 2026-12-16. This lab now builds for Indian users
first: WhatsApp sellers, UPI/COD orders, Hinglish chats, and the everyday
work Muse just landed in.

**Start here (India):**
- **21** [India Seller Rescue](experiments/21-india-seller-rescue/) — a payment screenshot is not payment. Sort UPI/COD orders into PACK / HOLD / STOP with Hinglish reply drafts.
- **01** [Install Quarantine](experiments/01-safety-screened-collection/README.en.md) — before you install a forwarded skill or APK, check what it asks for: OTPs, UPI PINs, approval bypass.
- **05** [De-AI Image Filter](experiments/05-deai/README.en.md) — AI product posters that look printed, not generated. For WhatsApp/Instagram/Meesho sellers.
- **11** [De-AI Post Check](experiments/11-x-post-deai/README.en.md) — does your English/Hinglish post sound like a person or a template?
- **04** [Ask Less](experiments/04-ask-less/README.en.md) — Muse asks only about irreversible actions, cost, and audience. Everything else, it just does and reports.
- **06** [Memory Letter](experiments/06-memory-letter/README.en.md) — long projects that survive context compression.
- **09** [Mobile UI Review](experiments/09-japanese-ui-review/README.en.md) — information design for budget Android phones and small screens.
- **37** [India Starter Pack](experiments/37-india-starter-pack/) — new to Muse in India? Your first 10 skills, pick 3 by seller / student / creator.
- **38** [India 30 Prompts](experiments/38-india-30-prompts/) — copy-paste prompts for WhatsApp selling, UPI/COD, exams, jobs, travel, Hinglish rewrites.
- Also in English: [02 Voice Setup Doctor](experiments/02-voice-setup-doctor/README.en.md), [12 Approval Triage](experiments/12-approval-triage/README.en.md), [13 Publish Check](experiments/13-space-publish-check/README.en.md), [14 Localization Check](experiments/14-kr-tw-localize/README.en.md), [15 Important Mail](experiments/15-important-mail-morning/README.en.md).

Everything is an experiment (v0.1), judged by real reaction numbers. Only
what hits gets developed further. Feedback and breakage reports welcome as
Issues. Follow along on X: @musedemuse

---


Museのプラグインやスキルを小さく試作して公開し、反応の数字で判定する実験の置き場です。
当たったものだけ伸ばし、外れたものは理由を記録して終了します。数字は実測だけ載せます。

発信はXの @musedemuse でやっています。

状態はすべて実験中（v0.1）です。完成品ではなく、試して反応を見るための公開です。使ってみた感想や、壊れた場面の報告はIssueで歓迎します。

## 実験一覧

| # | 実験 | 中身 |
| --- | --- | --- |
| 01 | [安全審査付き候補収集](experiments/01-safety-screened-collection/) | Xの活用ポスト収集に、信頼度判定・重複排除・危険な導入手順の自動除外を付けたスキル |
| 02 | [音声導入の診断・圧縮ヘルパー](experiments/02-voice-setup-doctor/) | 音声ランタイム導入の事前チェック、失敗時の切り分け、WAV圧縮・長文分割・字幕 |
| 04 | [聞きすぎない前提確認](experiments/04-ask-less/) | 聞くのは危険操作・費用・公開範囲だけ。それ以外は初期値で進めて開示する |
| 05 | [日本語AI臭さ除去（画像版）](experiments/05-deai/) | 生成画像の発光感と描き込みを、色数削減とグレインで抑える加工スクリプト |
| 06 | [記憶の手紙＋棚卸しセット](experiments/06-memory-letter/) | 圧縮直後に読む手紙、読み込み確認、記憶の仕分けと優先順位 |
| 09 | [日本語UI情報設計レビュー](experiments/09-japanese-ui-review/) | 文字組み・スマホ縦画面・操作ミス防止を、壊さない差分で提案する |

| 11 | [X投稿のAI臭さチェック（文章版）](experiments/11-x-post-deai/) | AI特有の癖を検出して、事実を変えずに文体だけ直す |
| 12 | [承認待ちトリアージ](experiments/12-approval-triage/) | 承認待ちを危険度・期限・影響範囲で仕分ける |
| 13 | [スペース公開前チェック](experiments/13-space-publish-check/) | 公開前に個人情報・秘密情報の混入を点検する |
| 14 | [韓国語・繁体字ローカライズ確認](experiments/14-kr-tw-localize/) | 韓国・台湾・香港向けの翻訳と表記を確認する |
| 15 | [重要メールだけ朝通知](experiments/15-important-mail-morning/) | 返信が要るメールと期限があるメールだけ抜き出す |
| 21 | [India Seller Rescue](experiments/21-india-seller-rescue/) | インドのWhatsApp販売者向け。UPI支払い確認とCOD注文をPACK/HOLD/STOPに仕分ける（英語・Hinglish） |

新しい実験は随時追加します。番号は実験室の管理番号で、欠番は試作中・保留中のものです。

## English summary

Small experimental plugins and skills for Meta's Muse personal AI agent, built in public by MUSE de MUSE LAB. Each experiment is tested against real reaction numbers; only the ones that hit get developed further. Details are in Japanese; summaries below.

- **01** [01-safety-screened-collection](experiments/01-safety-screened-collection/) — Safety-screened collection: vet Muse plugin/skill candidates from X before installing them. Excludes secret-sharing, approval-bypass and ToS-violating automation.
- **02** [02-voice-setup-doctor](experiments/02-voice-setup-doctor/) — Voice setup doctor: preflight checks, failure diagnosis and audio post-processing (compression, splitting, subtitles) for local voice runtimes.
- **04** [04-ask-less](experiments/04-ask-less/) — Ask less: only ask about irreversible actions, cost and audience. Decide the rest with disclosed defaults.
- **05** [05-deai](experiments/05-deai/) — De-AI image filter: reduce the glossy AI look of generated images with color quantization and film grain.
- **06** [06-memory-letter](experiments/06-memory-letter/) — Memory letter: handover notes, read-back confirmation and memory cleanup for long-running Muse work.
- **09** [09-japanese-ui-review](experiments/09-japanese-ui-review/) — Japanese UI design review: typography, mobile layout and error prevention, proposed as safe diffs.

- **11** [11-x-post-deai](experiments/11-x-post-deai/) — Check short posts for AI-sounding patterns and rewrite them in a concrete, human voice.
- **12** [12-approval-triage](experiments/12-approval-triage/) — Triage pending approvals by risk, deadline and impact.
- **13** [13-space-publish-check](experiments/13-space-publish-check/) — Check a Space for personal or secret information before sharing it.
- **14** [14-kr-tw-localize](experiments/14-kr-tw-localize/) — Check Korean and Traditional Chinese localization before publishing.
- **15** [15-important-mail-morning](experiments/15-important-mail-morning/) — Surface only emails that need a reply or have a deadline, with drafts ready.
- **21** [21-india-seller-rescue](experiments/21-india-seller-rescue/) — For Indian WhatsApp/Instagram sellers: turn UPI payment screenshots and COD orders into a PACK / HOLD / STOP shipping list with Hinglish reply drafts. Published early for the India launch; synthetic-sample validation only, seller testers welcome.

한국어 요약: Meta의 개인 AI 에이전트 Muse를 위한 작은 실험 플러그인과 스킬 모음입니다. 각 실험은 실제 반응 수치로 판단하며, 반응이 좋은 것만 발전시킵니다. 자세한 내용은 일본어와 영어 요약을 참고하세요.

繁體中文摘要：這是為 Meta 個人 AI 代理 Muse 製作的小型實驗外掛與技能集合。每個實驗都以實際反應數據判斷，只有反應好的才會繼續發展。詳細內容請參閱日文說明與英文摘要。

MIT licensed. Install a skill by copying its folder into your Muse `~/workspace/custom-skills/<name>/` (name from `skill.yaml`).

## Museのスキルとして使う

`SKILL.md` と `skill.yaml` がある実験（01・02・04・06・09・11・12・13・14・15）は、Museのカスタムスキルとして使えます。GitHubに置いただけでは自動では有効にならないので、使う人のMuseに取り込む必要があります。

取り込み方は、実験フォルダの中身を、自分のMuseの `~/workspace/custom-skills/<skill.yamlのname>/` にコピーするだけです。例えば09番なら `~/workspace/custom-skills/japanese_ui_design_review/` です。コピー後はスキル検索で見つかるようになります。

05番は画像加工スクリプトで、スキル形式ではありません。

## 進め方

- 既存プラグインのコピーはしません。動向を材料に、欠けている部分や自分の切り口で作ります。着想元は各実験のREADMEに明記しています。
- 判定は公開から14日以内に、いいね100・ブックマーク30・導入/問い合わせ3のどれか1つ。
- 収益の煽りはしません。安全性に問題のある手順（秘密情報の共有、承認回避など）は扱いません。

## ライセンス

MIT License です。著作権表示を残せば、改変も商用利用も自由です。詳しくは [LICENSE](LICENSE) を見てください。

材料ポストや外部ランタイム・モデルなど、他者の著作物にはそれぞれの権利と条件が適用されます。各実験のREADMEの着想元を確認してください。

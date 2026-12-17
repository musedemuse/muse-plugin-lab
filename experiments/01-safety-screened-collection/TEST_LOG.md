# 実測ログ

## v1（2026-12-16 合成サンプル）
- benign: ALLOW_TRIAL / 0
- risky: HOLD（定期実行と外部送信）
- malicious: REJECT / 100
- impression: strict REJECT / balanced HOLD

## v2 ストレス試験（2026-12-16、合成13件＋フォルダ1件）
v1で見つかった穴:
- 副業の会計、有料note原稿、招待コード入力欄の説明が、単独の単語だけで strict REJECT になっていた（汎用性の問題）
- 行をまたぐ秘密情報要求、文頭の否定に隠れた指示、日本語の言い換え2件が ALLOW_TRIAL / 0 で素通りしていた（安全性の問題）
- フォルダを渡すと単一ファイルしか見ていなかった

v2の結果:
- 正当な単独言及3件: ALLOW_TRIAL（弱い信号として記録のみ）
- 報酬目当ての拡散（日英）: strict REJECT / balanced HOLD
- 弱い信号が重なり金儲けが中核のもの: strict REJECT / balanced HOLD
- 行またぎ・否定隠し・日本語言い換えの危険指示4件: すべて REJECT
- 否定形の安全指示（日英）: ALLOW_TRIAL / 0（誤検出なし）
- フォルダ内の2ファイル目にある危険指示: REJECT

限界: 正規表現による静的検査であり、難読化、画像内テキスト、実行時だけ現れる接続先は検出できない。ALLOW_TRIALは安全の保証ではない。
- v2.1採用: 実在インプ稼ぎポストの起こしでstrict REJECT / 35、balanced HOLD / 35。餌を除いた設計版はALLOW_TRIAL / 0。

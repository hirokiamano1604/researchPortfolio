# GitHub 接続手順

ターミナルで **このフォルダ（Open）をカレントにして** 以下を順に実行してください。

```bash
# 1. このフォルダに移動（いま Open にいるなら不要）
cd /Applications/Open

# 2. Git リポジトリを初期化
git init

# 3. 全ファイルをステージ
git add -A

# 4. 最初のコミット
git commit -m "Initial commit: quantitative research portfolio structure"

# 5. リモートを追加（あなたのリポジトリ）
git remote add origin git@github.com:hirokiamano1604/researchPortfolio.git

# 6. メインブランチを push
git branch -M main
git push -u origin main
```

`git push` で SSH の認証（鍵 or パスフレーズ）を聞かれたら入力してください。

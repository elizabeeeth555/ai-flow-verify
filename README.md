# ai-flow-template

Issueに `flow:start` ラベルを付けると、実装→CI→レビュー→（修正）→マージまでを自動で進めるAI開発フローのテンプレート。仕組み本体は [ai-flow-core](https://github.com/elizabeeeth555/ai-flow-core)（`.ai-flow/config/flow.yml` の `central.sha` で固定）にあり、このテンプレートは入口・段ワークフロー・設定・運用文書を提供する。

## 使い方

1. 「Use this template」で新しいrepoを作る（**Include all branches は選ばない**）。
2. [docs/SETUP_CHECKLIST.md](docs/SETUP_CHECKLIST.md) を上から順に実行する。
3. この README をアプリの概要・起動方法に置き換える（テンプレートの README は複製先で不要）。

資料の役割は [docs/README.md](docs/README.md)。全プロジェクト共通の文書（G）は変更せず、プロジェクト固有の文書（P）だけを書き換える。

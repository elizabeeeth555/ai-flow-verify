# PROJECT — アプリ固有の設定

> 複製後に設定する雛形（P：プロジェクト固有）。**未設定＝未確認**であり、承認・実施済みとは扱わない。共通ルールは [WORKFLOW](WORKFLOW.md)。AGENTS.md・WORKFLOW等の共通文書にはアプリ固有の内容を書かず、ここに書く。

## 基本情報

- プロジェクト名：**ai-flow-verify**
- 目的と対象ユーザー：ai-flowテンプレートの動作検証（使い捨てrepo）。対象はテンプレートの保守者
- 最初に確認するMVP／PoC：税込価格計算モジュール（具体的な動作はSPEC V-001）
- 対象GitHub（owner/repo）：elizabeeeth555/ai-flow-verify
- 対応環境・技術・ローカル開発環境：Python 3（標準ライブラリのunittestのみ。外部依存なし）
- 費用上限・外部サービス：**未設定**
- 一括検証コマンド（`check`相当）：`python3 tools/run_tests.py`（unittestを実行し、テスト0件・全件skip・失敗はexit 1。[CODING_STANDARDS 7.4](CODING_STANDARDS.md)）。`.github/workflows/ci.yml` の check 行と `.ai-flow/config/flow.yml` の `test.command` と**同じ内容**にする
- 公開／自動デプロイの影響・承認済み例外：**未設定**
- 実行環境の注意（CLI・ネットワーク等の環境依存事項）：**未設定**
- 導入状態：**未設定**（main反映済み／未マージ／SHA／未確認を区別）

## 資料の設定

- 確定仕様：`docs/SPEC.md`。独立した機能は必要なときだけ別ファイル（`flow.yml` の `spec_paths` に加える）。
- 壁打ちメモの置き場所：**未設定**
- 実行作業：対象repoのGitHub Issues。実装差分・CI・マージ：PR・Actions・Git。

## 作業権限

共通の承認ルールは [WORKFLOW「権限」](WORKFLOW.md#権限)が正本。ここには**このアプリの値と例外だけ**を書く。未設定の例外は「なし」として扱う。

| 項目 | このアプリの値 |
|---|---|
| repo設定「Automatically delete head branches」 | **未設定**（有効／無効／未確認） |
| main直接編集の例外許可 | **未設定**（例外なし） |
| 既存自動デプロイ・公開連動 | **未設定**。ある場合は具体的な範囲を書き、デプロイ設定ファイルを `flow.yml` の `strict_paths` に入れる |

## ガードの追加

- 共通の `forbidden_paths`・`strict_paths` に足した値と理由：**なし**（正本は `.ai-flow/config/flow.yml`。ここは説明）

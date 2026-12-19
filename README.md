# ai-flow-verify

[ai-flow-template](https://github.com/elizabeeeth555/ai-flow-template) の動作を確かめるための**検証用repo（使い捨て）**。Pythonの小さなモジュール（税込価格計算、`src/pricing.py`）とunittestだけを置いている。仕様は [docs/SPEC.md](docs/SPEC.md)、プロジェクト固有の設定は [docs/PROJECT.md](docs/PROJECT.md)。

## 検証コマンド

```sh
python3 tools/run_tests.py
```

`tests/` のunittestを実行する。`unittest discover` はテスト0件でも成功扱いになるため、このラッパーでテスト0件・全件skip・失敗のいずれもexit 1にする。同じコマンドを `.github/workflows/ci.yml` と `.ai-flow/config/flow.yml` の `test.command` でも使う。

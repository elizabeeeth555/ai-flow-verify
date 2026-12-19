# SPEC — 採用済み仕様の正本

> 確定した仕様だけを書く（未確定の内容を置かない）。書式の正本は [spec-issue「SPECの書式」](workflow/spec-issue.md#specの書式必須)：見出しは `## <仕様ID> <仕様名>`（`###` にしない）、実装状態は `impl-status` マーカーの間に書く。実装・レビュー・マージの状況はIssue／PR／CIを参照する。

## V-001 税込価格計算

対象スコープ：テンプレート検証用の小さな計算モジュール（`src/pricing.py`）

- 関数 `price_with_tax(price, rate=10)` は、税抜価格 `price`（円）と税率 `rate`（%）から税込価格（円）を整数で返す。
- 税込価格は `price * (100 + rate) / 100` の小数点以下を切り捨てた値とする（例：`price_with_tax(100)` は 110、`price_with_tax(99)` は 108、`price_with_tax(200)` は 220）。
- `rate` を省略したときの税率は10%とする。
- `price` と `rate` は0以上の整数に限る。負数、整数以外（小数・文字列・真偽値）は `ValueError` とする。

<!-- impl-status:start -->
状態：実装済み
<!-- impl-status:end -->

## V-002 割引価格計算

対象スコープ：テンプレート検証用の小さな計算モジュール（`src/pricing.py`）

- 関数 `price_with_discount(price, discount_rate)` は、価格 `price`（円）と割引率 `discount_rate`（%）から割引後価格（円）を整数で返す。
- 割引後価格は `price * (100 - discount_rate) / 100` の小数点以下を切り捨てた値とする（例：`price_with_discount(1000, 10)` は 900、`price_with_discount(999, 10)` は 899）。
- `discount_rate` は0以上100以下の整数に限る。範囲外、整数以外（小数・文字列・真偽値）は `ValueError` とする。
- `price` は0以上の整数に限る。負数、整数以外は `ValueError` とする。

<!-- impl-status:start -->
状態：実装済み
<!-- impl-status:end -->

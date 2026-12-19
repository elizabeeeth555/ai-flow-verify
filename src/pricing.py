"""税込価格計算（SPEC V-001）。"""

DEFAULT_TAX_RATE = 10


def _check_int(name: str, value: int) -> None:
    # bool は int のサブクラスだが数値として受け付けない
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{name} must be an int: {value!r}")
    if value < 0:
        raise ValueError(f"{name} must be >= 0: {value!r}")


def price_with_tax(price: int, rate: int = DEFAULT_TAX_RATE) -> int:
    """税抜価格（円）と税率（%）から税込価格（円）を返す。端数は切り捨て。"""
    _check_int("price", price)
    _check_int("rate", rate)
    return price * (100 + rate) // 100

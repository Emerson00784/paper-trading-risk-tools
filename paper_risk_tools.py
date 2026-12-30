"""Transparent risk calculations for paper trading and backtesting.

Core calculations.

All rates are decimal fractions: 0.001 means 0.1%. Prices and balances can
use any consistent currency unit. These functions never place orders.
"""

from __future__ import annotations


def _positive(name: str, value: float) -> float:
    value = float(value)
    if value <= 0:
        raise ValueError(f"{name} must be greater than zero")
    return value


def _non_negative(name: str, value: float) -> float:
    value = float(value)
    if value < 0:
        raise ValueError(f"{name} must not be negative")
    return value


def _side(side: str) -> str:
    normalized = side.strip().lower()
    if normalized not in {"long", "short"}:
        raise ValueError("side must be 'long' or 'short'")
    return normalized


def reward_risk_ratio(
    entry: float,
    stop: float,
    target: float,
    side: str = "long",
) -> float:
    """Return potential reward divided by planned risk.

    A result of 2.0 means the target distance is twice the stop distance,
    before fees and slippage.
    """

    entry = _positive("entry", entry)
    stop = _positive("stop", stop)
    target = _positive("target", target)
    side = _side(side)

    if side == "long":
        risk = entry - stop
        reward = target - entry
    else:
        risk = stop - entry
        reward = entry - target

    if risk <= 0:
        raise ValueError("stop must be on the loss side of entry")
    if reward <= 0:
        raise ValueError("target must be on the profit side of entry")
    return reward / risk


def position_size(
    account_balance: float,
    risk_percent: float,
    entry: float,
    stop: float,
) -> float:
    """Return units to trade for a chosen maximum account-risk percentage.

    ``risk_percent=1`` means risking 1% of ``account_balance`` if price moves
    from entry to stop, before fees and slippage.
    """

    account_balance = _positive("account_balance", account_balance)
    risk_percent = _positive("risk_percent", risk_percent)
    if risk_percent > 100:
        raise ValueError("risk_percent must not exceed 100")
    entry = _positive("entry", entry)
    stop = _positive("stop", stop)

    distance = abs(entry - stop)
    if distance == 0:
        raise ValueError("entry and stop must differ")

    risk_amount = account_balance * risk_percent / 100
    return risk_amount / distance


def net_pnl(
    entry: float,
    exit_price: float,
    quantity: float,
    fee_rate: float = 0.0,
    slippage_rate: float = 0.0,
    side: str = "long",
) -> float:
    """Return paper-trading profit/loss after percentage costs.

    Fees and slippage are charged on both entry and exit notional value.
    This is a deliberately simple simulation model, not an exchange fill
    guarantee.
    """

    entry = _positive("entry", entry)
    exit_price = _positive("exit_price", exit_price)
    quantity = _positive("quantity", quantity)
    fee_rate = _non_negative("fee_rate", fee_rate)
    slippage_rate = _non_negative("slippage_rate", slippage_rate)
    side = _side(side)

    direction = 1 if side == "long" else -1
    gross = direction * (exit_price - entry) * quantity
    costs = (entry + exit_price) * quantity * (fee_rate + slippage_rate)
    return gross - costs

def max_drawdown_percent(equity_curve: list[float]) -> float:
    """Return the largest peak-to-trough decline as a positive percentage.

    Example: ``[100, 120, 90, 110]`` returns ``25.0`` because equity fell
    from 120 to 90. Every equity value must be greater than zero.
    """

    values = [_positive("equity value", value) for value in equity_curve]
    if not values:
        raise ValueError("equity_curve must not be empty")

    peak = values[0]
    worst = 0.0
    for value in values:
        peak = max(peak, value)
        worst = max(worst, (peak - value) / peak * 100)
    return worst


def profit_factor(trade_pnls: list[float]) -> float:
    """Return gross profit divided by gross loss for paper trades.

    Returns ``float("inf")`` when there are profits and no losses. Raises
    ``ValueError`` for an empty list or when every trade is exactly zero.
    """

    values = [float(value) for value in trade_pnls]
    if not values:
        raise ValueError("trade_pnls must not be empty")

    gross_profit = sum(value for value in values if value > 0)
    gross_loss = -sum(value for value in values if value < 0)
    if gross_loss == 0:
        if gross_profit == 0:
            raise ValueError("profit factor is undefined when all trades are zero")
        return float("inf")
    return gross_profit / gross_loss


def expectancy(trade_pnls: list[float]) -> float:
    """Return the average paper-trading profit/loss per trade."""

    values = [float(value) for value in trade_pnls]
    if not values:
        raise ValueError("trade_pnls must not be empty")
    return sum(values) / len(values)


__all__ = [
    "expectancy",
    "max_drawdown_percent",
    "net_pnl",
    "position_size",
    "profit_factor",
    "reward_risk_ratio",
]
__version__ = "0.2.0"

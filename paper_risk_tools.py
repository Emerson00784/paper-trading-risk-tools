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

__all__ = ["net_pnl", "position_size", "reward_risk_ratio"]
__version__ = "0.1.0"

"""Runnable example for Paper Trading Risk Tools.

Run from the repository root:

    python examples/basic_usage.py
"""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from paper_risk_tools import (  # noqa: E402
    expectancy,
    max_drawdown_percent,
    net_pnl,
    position_size,
    profit_factor,
    reward_risk_ratio,
)


def main() -> None:
    rr = reward_risk_ratio(entry=100, stop=95, target=110, side="long")
    quantity = position_size(
        account_balance=1_000,
        risk_percent=1,
        entry=100,
        stop=95,
    )
    pnl = net_pnl(
        entry=100,
        exit_price=110,
        quantity=quantity,
        fee_rate=0.001,
        slippage_rate=0.0005,
        side="long",
    )
    drawdown = max_drawdown_percent([1_000, 1_080, 972, 1_020])
    trades = [20, -10, 10, -5]

    print(f"Reward/risk: {rr:.2f}")
    print(f"Position size: {quantity:.2f} units")
    print(f"Net paper PnL: {pnl:.2f}")
    print(f"Maximum drawdown: {drawdown:.2f}%")
    print(f"Profit factor: {profit_factor(trades):.2f}")
    print(f"Expectancy per trade: {expectancy(trades):.2f}")


if __name__ == "__main__":
    main()

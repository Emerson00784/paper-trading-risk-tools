# Paper Trading Risk Tools

[![Tests](https://github.com/Emerson00784/paper-trading-risk-tools/actions/workflows/tests.yml/badge.svg)](https://github.com/Emerson00784/paper-trading-risk-tools/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](pyproject.toml)

Small, dependency-free Python utilities for studying trade risk before any
real-money decision. The project is intentionally limited to transparent
calculations used in paper trading and backtesting.

It does **not** place orders, connect to exchanges, hold credentials, provide
trading signals, or promise returns.

## Features

- Reward-to-risk ratio for long and short setups.
- Position sizing from an account balance and maximum risk percentage.
- Net paper-trading profit/loss after percentage fees and slippage.
- Maximum drawdown from an equity curve.
- Profit factor and expectancy from a list of paper-trade results.
- Clear validation errors instead of silent, misleading results.

## Quick start

Clone the repository and run the example:

```bash
git clone https://github.com/Emerson00784/paper-trading-risk-tools.git
cd paper-trading-risk-tools
python examples/basic_usage.py
```

Or use the functions directly:

```python
from paper_risk_tools import (
    expectancy,
    max_drawdown_percent,
    net_pnl,
    position_size,
    profit_factor,
    reward_risk_ratio,
)

rr = reward_risk_ratio(entry=100, stop=95, target=110, side="long")
# 2.0

quantity = position_size(
    account_balance=1_000,
    risk_percent=1,
    entry=100,
    stop=95,
)
# 2.0 units, risking 10 before costs

pnl = net_pnl(
    entry=100,
    exit_price=110,
    quantity=quantity,
    fee_rate=0.001,
    slippage_rate=0.0005,
    side="long",
)

drawdown = max_drawdown_percent([1_000, 1_080, 972, 1_020])
# 10.0

trades = [20, -10, 10, -5]
factor = profit_factor(trades)   # 2.0
average = expectancy(trades)     # 3.75
```

## API

| Function | Purpose |
| --- | --- |
| `reward_risk_ratio(entry, stop, target, side="long")` | Potential reward divided by planned risk |
| `position_size(account_balance, risk_percent, entry, stop)` | Units for a chosen maximum account-risk percentage |
| `net_pnl(entry, exit_price, quantity, fee_rate=0, slippage_rate=0, side="long")` | Paper PnL after percentage costs on entry and exit |
| `max_drawdown_percent(equity_curve)` | Largest peak-to-trough decline, as a positive percentage |
| `profit_factor(trade_pnls)` | Gross profit divided by gross loss |
| `expectancy(trade_pnls)` | Average profit/loss per paper trade |

Rates are decimal fractions: `0.001` means 0.1%.

## Run the tests

```bash
python -m unittest -v
```

GitHub Actions runs the same test suite on Python 3.10, 3.11, 3.12, and 3.13.

## Project status

Early public release by an independent developer in Brazil. The tools were
separated from a private paper-trading research project so the risk math can
be inspected, tested, and improved in public without exposing private
strategy code, credentials, account data, or live-trading controls.

## Roadmap

- More worked examples with complete paper-trading journals.
- Additional portfolio metrics with documented formulas.
- Portuguese documentation alongside the English README.
- A packaged release if the project finds real users.

Suggestions and corrections are welcome through GitHub Issues. Please read
[CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## Disclaimer

For education, simulation, and software testing only. This is not financial
advice. Paper results do not prove real-money performance.

## License

MIT. See [LICENSE](LICENSE).

# Paper Trading Risk Tools

Small, dependency-free Python utilities for studying trade risk before any
real-money decision. The project is intentionally limited to transparent
calculations used in paper trading and backtesting:

- reward-to-risk ratio for long and short setups;
- position sizing from an account balance and a maximum risk percentage;
- net paper-trading profit/loss after percentage fees and slippage.

It does **not** place orders, connect to exchanges, hold credentials, provide
trading signals, or promise returns.

## Example

```python
from paper_risk_tools import net_pnl, position_size, reward_risk_ratio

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
```

## Run the tests

```bash
python -m unittest -v
```

## Project status

Early public release by an independent developer in Brazil. The tools were
separated from a private paper-trading research project so the risk math can
be inspected, tested, and improved in public without exposing private
strategy code, credentials, account data, or live-trading controls.

## Disclaimer

For education, simulation, and software testing only. This is not financial
advice. Paper results do not prove real-money performance.

## License

MIT. See [LICENSE](LICENSE).

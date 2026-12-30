# Contributing

Thank you for helping improve Paper Trading Risk Tools.

## Before you start

- Search existing issues before opening a new one.
- Keep changes focused: one calculation, fix, or documentation improvement
  per pull request.
- Do not add exchange connections, order placement, credential handling,
  trading signals, or profit promises. This project is only for transparent
  paper-trading and backtesting calculations.

## Development

No third-party dependencies are required. Use Python 3.10 or newer.

```bash
git clone https://github.com/Emerson00784/paper-trading-risk-tools.git
cd paper-trading-risk-tools
python -m unittest -v
python examples/basic_usage.py
```

## Pull requests

1. Explain the formula or behavior you changed and why.
2. Add or update tests for every calculation change.
3. Update the README and CHANGELOG when the public API changes.
4. Make sure `python -m unittest -v` passes.

By contributing, you agree that your contribution will be licensed under the
MIT License used by this project.

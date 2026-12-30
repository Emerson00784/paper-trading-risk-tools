import unittest

from paper_risk_tools import (
    expectancy,
    max_drawdown_percent,
    net_pnl,
    position_size,
    profit_factor,
    reward_risk_ratio,
)


class RewardRiskRatioTests(unittest.TestCase):
    def test_long_setup(self):
        self.assertEqual(
            reward_risk_ratio(entry=100, stop=95, target=110),
            2.0,
        )

    def test_short_setup(self):
        self.assertEqual(
            reward_risk_ratio(entry=100, stop=105, target=90, side="short"),
            2.0,
        )

    def test_rejects_stop_on_profit_side(self):
        with self.assertRaises(ValueError):
            reward_risk_ratio(entry=100, stop=101, target=110)


class PositionSizeTests(unittest.TestCase):
    def test_one_percent_risk(self):
        self.assertEqual(
            position_size(
                account_balance=1_000,
                risk_percent=1,
                entry=100,
                stop=95,
            ),
            2.0,
        )

    def test_rejects_zero_stop_distance(self):
        with self.assertRaises(ValueError):
            position_size(
                account_balance=1_000,
                risk_percent=1,
                entry=100,
                stop=100,
            )


class NetPnlTests(unittest.TestCase):
    def test_long_profit_after_costs(self):
        result = net_pnl(
            entry=100,
            exit_price=110,
            quantity=2,
            fee_rate=0.001,
            slippage_rate=0.0005,
        )
        self.assertAlmostEqual(result, 19.37)

    def test_short_profit_without_costs(self):
        self.assertEqual(
            net_pnl(entry=100, exit_price=90, quantity=2, side="short"),
            20.0,
        )

    def test_rejects_negative_fee(self):
        with self.assertRaises(ValueError):
            net_pnl(entry=100, exit_price=110, quantity=1, fee_rate=-0.1)


class PortfolioMetricTests(unittest.TestCase):
    def test_max_drawdown_percent(self):
        self.assertEqual(max_drawdown_percent([100, 120, 90, 110]), 25.0)

    def test_max_drawdown_rejects_empty_curve(self):
        with self.assertRaises(ValueError):
            max_drawdown_percent([])

    def test_profit_factor(self):
        self.assertEqual(profit_factor([20, -10, 10, -5]), 2.0)

    def test_profit_factor_without_losses_is_infinite(self):
        self.assertEqual(profit_factor([10, 5]), float("inf"))

    def test_expectancy(self):
        self.assertEqual(expectancy([20, -10, 10, -5]), 3.75)

    def test_expectancy_rejects_empty_list(self):
        with self.assertRaises(ValueError):
            expectancy([])


if __name__ == "__main__":
    unittest.main()

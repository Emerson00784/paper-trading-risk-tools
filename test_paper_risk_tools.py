import unittest

from paper_risk_tools import net_pnl, position_size, reward_risk_ratio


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


if __name__ == "__main__":
    unittest.main()

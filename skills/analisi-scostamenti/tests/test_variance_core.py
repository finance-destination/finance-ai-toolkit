"""Synthetic reference-math tests, not LLM/platform validation."""
import unittest
from decimal import Decimal
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from variance_core import (delta, rate_delta, window, prior_window, aggregate,
                           ratio, eac, flexible_budget, cost_bridge, fx_bridge, pvm, dec)


class VarianceTest(unittest.TestCase):
    def test_budget_actual(self):
        rev, costs = delta(110, 100), delta(85, 80)
        self.assertEqual(rev["growth_pct"], 10)
        self.assertEqual(costs["growth_pct"], Decimal("6.25"))
        self.assertEqual(rev["delta"] - costs["delta"], 25 - 20)

    def test_zero_base(self):
        d = delta(5, 0)
        self.assertEqual(d["delta"], 5)
        self.assertIsNone(d["growth_pct"])
        self.assertIsNone(d["normalized_pct"])

    def test_negative_base(self):
        d = delta(-5, -10)
        self.assertIsNone(d["growth_pct"])
        self.assertEqual(d["normalized_pct"], 50)

    def test_sign_transition(self):
        self.assertEqual(delta(-5, 10)["flag"], "sign_transition")
        self.assertIsNone(delta(-5, 10)["growth_pct"])

    def test_rate(self):
        self.assertEqual(rate_delta("25.5", "20.0"), {"pp": Decimal("5.5"), "bp": Decimal("550")})

    def test_ytd_and_py(self):
        periods = window("2026-11", "YTD")
        ref = prior_window(periods)
        self.assertEqual((periods[0], periods[-1], len(periods)), ("2026-01", "2026-11", 11))
        self.assertEqual((ref[0], ref[-1]), ("2025-01", "2025-11"))
        self.assertEqual(aggregate(dict.fromkeys(periods, 12), periods) -
                         aggregate(dict.fromkeys(ref, 10), ref), 22)

    def test_fiscal_ytd_qtd(self):
        self.assertEqual(window("2026-11", "YTD", 7)[0], "2026-07")
        self.assertEqual(window("2026-11", "QTD", 7), ["2026-10", "2026-11"])
        self.assertEqual(window("2026-11", "QTD", 2), ["2026-11"])

    def test_ttm_py(self):
        p = window("2026-11", "TTM")
        ref = prior_window(p)
        self.assertEqual((p[0], p[-1], len(p)), ("2025-12", "2026-11", 12))
        self.assertEqual((ref[0], ref[-1], len(ref)), ("2024-12", "2025-11", 12))
        self.assertEqual(aggregate(dict.fromkeys(p, 12), p) -
                         aggregate(dict.fromkeys(ref, 10), ref), 24)

    def test_demonstration_multibenchmark(self):
        actual = {"2024-12": 8, "2025-12": 11}
        actual.update(dict.fromkeys(window("2025-11", "YTD"), 10))
        actual.update(dict.fromkeys(window("2026-11", "YTD"), 12))
        yd = window("2026-11", "YTD")
        ttm = window("2026-11", "TTM")
        fy = window("2026-12", "FY")
        budget = dict.fromkeys(fy, 11)
        self.assertEqual((actual["2026-11"], actual["2025-11"]), (12, 10))
        self.assertEqual((aggregate(actual, yd), aggregate(actual, prior_window(yd)),
                          aggregate(budget, yd)), (132, 110, 121))
        self.assertEqual((aggregate(actual, ttm), aggregate(actual, prior_window(ttm))), (143, 118))
        self.assertEqual((eac(actual, {"2026-12": 15}, fy, "2026-11"), aggregate(budget, fy)), (147, 132))

    def test_rolling(self):
        self.assertEqual(window("2026-01", "ROLL", n=3), ["2025-11", "2025-12", "2026-01"])

    def test_missing_month(self):
        with self.assertRaises(ValueError):
            aggregate({"2026-01": 0}, ["2026-01", "2026-02"])

    def test_null_not_zero(self):
        with self.assertRaises(ValueError):
            aggregate({"2026-01": None}, ["2026-01"])
        self.assertEqual(aggregate({"2026-01": 0}, ["2026-01"]), 0)

    def test_duplicate_window(self):
        with self.assertRaises(ValueError):
            aggregate({"2026-01": 1}, ["2026-01", "2026-01"])

    def test_stock_not_sum(self):
        self.assertEqual(aggregate({"2026-01": 100, "2026-02": 120},
                                   ["2026-01", "2026-02"], "stock"), 120)
        with self.assertRaises(ValueError):
            aggregate({"2026-01": 100}, ["2026-01", "2026-02"], "stock")

    def test_weighted_ratio(self):
        p = ["2026-01", "2026-02"]
        self.assertEqual(ratio(dict(zip(p, [20, 10])), dict(zip(p, [100, 20])), p), 25)
        self.assertIsNone(ratio(dict.fromkeys(p, 1), dict.fromkeys(p, 0), p))

    def test_fy_boundary(self):
        with self.assertRaises(ValueError):
            window("2026-11", "FY")
        self.assertEqual(window("2027-06", "FY", 7)[0], "2026-07")

    def test_eac(self):
        p = window("2026-12", "FY")
        result = eac(dict.fromkeys(p[:11], 12), {p[-1]: 15}, p, p[-2])
        self.assertEqual(result, 147)
        with self.assertRaises(ValueError):
            eac(dict.fromkeys(p[:11], 12), dict.fromkeys(p, 15), p, p[-2])
        with self.assertRaises(ValueError):
            eac(dict.fromkeys(p[:10], 12), {p[-1]: 15}, p, p[-2])

    def test_flex(self):
        d = flexible_budget(300, 4, 100, 120, 750)
        self.assertEqual((d["static"], d["flexible"], d["activity"], d["vs_flexible"],
                          d["delta"], d["residual"]), (700, 780, 80, -30, 50, 0))

    def test_cost(self):
        d = cost_bridge(100, 110, 4, 5)
        self.assertEqual((d["consumption"], d["price"], d["delta"], d["residual"]), (40, 110, 150, 0))

    def test_fx(self):
        d = fx_bridge(100, 110, "0.9", "0.8")
        self.assertEqual((d["local"], d["fx"], d["delta"], d["residual"]), (9, -11, -2, 0))

    def test_pvm(self):
        d = pvm({"X": (60, 10), "Y": (40, 20)}, {"X": (66, 11), "Y": (54, 19)})
        self.assertEqual((d["base"], d["observed"], d["volume"], d["mix"], d["price"],
                          d["delta"], d["residual"]), (1400, 1752, 280, 60, 12, 352, 0))

    def test_pvm_incompatible(self):
        with self.assertRaises(ValueError):
            pvm({"X": (100, 10)}, {"Y": (100, 10)})
        with self.assertRaises(ValueError):
            pvm({"X": (0, 10)}, {"X": (100, 10)})

    def test_invalid_decimal_or_date(self):
        for x in (None, float("nan"), 1.1, True, "NaN", "bad"):
            with self.assertRaises(ValueError):
                dec(x)
        with self.assertRaises(ValueError):
            window("2026-13", "YTD")

    def test_bad_window_type(self):
        for periods in ("2026-01", [None], [["2026-01"]]):
            with self.assertRaises(ValueError):
                aggregate({}, periods)
        with self.assertRaises(ValueError):
            window("2026-01", None)

    def test_bad_pvm_shape(self):
        for base, observed in [([], []), ({"X": (1,)}, {"X": (1, 2)}),
                               ({1: (1, 2)}, {1: (1, 2)})]:
            with self.assertRaises(ValueError):
                pvm(base, observed)

    def test_eac_boundary_and_mapping(self):
        fy = window("2026-12", "FY")
        self.assertEqual(eac({}, dict.fromkeys(fy, 2), fy, None), 24)
        self.assertEqual(eac(dict.fromkeys(fy, 3), {}, fy, fy[-1]), 36)
        with self.assertRaises(ValueError):
            eac([], dict.fromkeys(fy, 2), fy, None)

    def test_pvm_fractional_residual(self):
        d = pvm({"X": (1, 1), "Y": (2, 2)}, {"X": (2, 2), "Y": (2, 3)})
        self.assertEqual(d["delta"], 5)
        self.assertLess(abs(d["residual"]), Decimal("1e-24"))

    def test_nonpositive_ratio_base(self):
        p = ["2026-01"]
        self.assertIsNone(ratio({p[0]: 2}, {p[0]: -1}, p))

    def test_discontinuous_window(self):
        with self.assertRaises(ValueError):
            aggregate({}, ["2026-01", "2026-03"])


if __name__ == "__main__":
    unittest.main()

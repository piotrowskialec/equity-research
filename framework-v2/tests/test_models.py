"""The four engine models that build a company's 3-year value, checked by hand."""
import json
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine import biotech, financials, growth, real_assets  # noqa: E402
from engine.common import interp, validate_scenarios  # noqa: E402

EXAMPLES = ROOT / "engine" / "examples"


class Growth(unittest.TestCase):
    C = {"type": "growth", "ticker": "G", "price": 10.0, "shares_mn": 100.0, "net_debt_mn": 0.0,
         "revenue0_mn": 1000.0, "fcf0_mn": 100.0,
         "scenarios": {"Flat": {"prob": 1.0, "growth_y1": 0.0, "growth_y3": 0.0, "margin_y3": 0.10,
                                "multiple_y3": 10, "share_change": 0.0}}}

    def test_flat_business_keeps_its_cash(self):
        sc, rows = growth.project(self.C)
        # FCF 100 a year is kept: net debt -300 after 3 years; price = (100 x 10 + 300) / 100 = 13.00
        self.assertAlmostEqual(sc["Flat"]["price"], 13.0)
        self.assertEqual([r["net_debt_mn"] for r in rows], [-100.0, -200.0, -300.0])

    def test_buybacks_happen_at_the_modelled_price(self):
        c = json.loads(json.dumps(self.C))
        c["scenarios"]["Flat"]["share_change"] = -0.10
        sc, rows = growth.project(c)
        sh, nd = 100.0, 0.0
        for _ in range(3):
            nd -= 100.0
            px = (1000.0 - nd) / sh
            nd += 0.10 * sh * px                       # the cash spent buying 10% of the shares at that price
            sh *= 0.90
        self.assertAlmostEqual(sc["Flat"]["price"], (1000.0 - nd) / sh)

    def test_dividends_leave_the_company(self):
        sc, _ = growth.project(dict(self.C, dividend_payout_of_fcf=0.5))
        self.assertAlmostEqual(sc["Flat"]["divs"], 3 * 50.0 / 100.0)
        self.assertAlmostEqual(sc["Flat"]["price"], (1000.0 + 150.0) / 100.0)


class Financial(unittest.TestCase):
    def test_book_grows_by_kept_earnings(self):
        c = {"type": "financial", "ticker": "B", "price": 20.0, "tangible_book_per_share": 20.0, "payout_ratio": 0.5,
             "scenarios": {"S": {"prob": 1.0, "roe_y1": 0.10, "roe_y3": 0.10, "price_to_book_y3": 1.0}}}
        sc, _ = financials.project(c)
        self.assertAlmostEqual(sc["S"]["price"], 20.0 * 1.05 ** 3)
        self.assertAlmostEqual(sc["S"]["divs"], sum(0.5 * 0.10 * 20.0 * 1.05 ** t for t in range(3)))

    def test_fair_price_to_book(self):
        self.assertAlmostEqual(financials.fair_price_to_book(0.15, 0.10, 0.05), 2.0)


class RealAsset(unittest.TestCase):
    def test_affo_per_share_and_dividends(self):
        c = json.loads((EXAMPLES / "real-asset-example.json").read_text())
        sc, _ = real_assets.project(c)
        s = c["scenarios"]["Bad"]
        a, divs = c["affo_per_share0"], 0.0
        for t in range(1, 4):
            a *= (1 + interp(s["affo_growth_y1"], s["affo_growth_y3"], t, 1, 3)) / (1 + s.get("share_change", 0.0))
            divs += a * c["payout_ratio"]
        self.assertAlmostEqual(sc["Bad"]["price"], a * s["price_to_affo_y3"])
        self.assertAlmostEqual(sc["Bad"]["divs"], divs)


class Biotech(unittest.TestCase):
    def test_outcome_chances_add_to_one(self):
        c = json.loads((EXAMPLES / "biotech-example.json").read_text())
        sc, facts = biotech.project(c)
        validate_scenarios(sc)
        self.assertGreater(len(sc), 1)


class Checks(unittest.TestCase):
    def test_chances_must_add_to_one(self):
        with self.assertRaises(ValueError):
            validate_scenarios({"A": {"prob": 0.6}, "B": {"prob": 0.6}})


if __name__ == "__main__":
    unittest.main()

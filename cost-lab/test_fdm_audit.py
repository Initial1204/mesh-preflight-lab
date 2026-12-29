"""Offline regression and boundary tests for the FDM plate audit."""

from fractions import Fraction as F
from pathlib import Path
import unittest

from fdm_audit import INPUT, audit, calculate, check, display, parse, rows

HERE = Path(__file__).parent
PLATES = HERE / "plates.csv"
EXPECTED = HERE / "expected.csv"
SAMPLES = {row["case"]: row for row in rows(PLATES, INPUT)}


def cost(case, **changes):
    return calculate(parse({**SAMPLES[case], **changes}))


class BatchChecks(unittest.TestCase):
    def test_displayed_amounts(self):
        results = audit(PLATES)
        self.assertEqual(len(results), 11)
        check(results, EXPECTED)

    def test_corrupt_reference_is_detected(self):
        results = audit(PLATES)
        results[0]["plate_usd"] = "6.34"
        with self.assertRaisesRegex(ValueError, "example plate_usd"):
            check(results, EXPECTED)

    def test_invalid_inputs(self):
        for values in [
            {"grams": ""}, {"extra_pct": "-1"}, {"usd_per_kg": "inf"},
            {"parts": "0"}, {"parts": "2.1"}, {"minutes": "60"},
            {"hours": "0", "minutes": "0"}, {"fail_pct": "100"},
            {"failed_cost_pct": "101"}, {"labor_minutes": "1e3"},
        ]:
            with self.subTest(values=values), self.assertRaises(ValueError):
                cost("example", **values)

    def test_fractional_hour(self):
        x = cost("example")
        self.assertEqual(x["energy_usd"], F("0.108"))
        self.assertEqual(x["plate_usd"], F("6.348"))
        self.assertEqual(x["part_usd"], F("2.116"))


class FailureModel(unittest.TestCase):
    def test_partial_loss(self):
        late = cost("late_failure")
        early = cost("early_failure")
        self.assertEqual(late["expected_plate_usd"], 10)
        self.assertEqual(early["expected_plate_usd"], F("8.50"))
        self.assertEqual(early["expected_part_usd"], F("4.25"))

    def test_geometric_sum(self):
        # Independent check using the chance of each additional failed attempt.
        p = F(1, 5)
        spent = F(8)
        for n in range(1, 13):
            spent += 2 * p**n
        remaining = 2 * p**13 / (1 - p)
        self.assertEqual(spent + remaining, cost("early_failure")["expected_plate_usd"])
        self.assertLess(remaining, F(1, 1_000_000))

    def test_limits(self):
        self.assertEqual(cost("stress_case")["expected_plate_usd"], 800)
        self.assertEqual(cost("late_failure", fail_pct="0")["expected_plate_usd"], 8)
        self.assertEqual(cost("late_failure", failed_cost_pct="0")["expected_plate_usd"], 8)


class Allocation(unittest.TestCase):
    def test_half_cent(self):
        x = cost("half_cent")
        self.assertEqual(display(x["plate_usd"]), "1.01")
        self.assertEqual(display(x["part_usd"]), "0.50")
        self.assertEqual(display(F("0.004999")), "<0.01")
        self.assertEqual(display(F("0.005")), "0.01")
        self.assertEqual(display(F(0)), "0.00")

    def test_add_before_rounding(self):
        x = cost("four_ties")
        for key in ["material_usd", "energy_usd", "labor_usd", "wear_usd"]:
            self.assertEqual(x[key], F("0.005"))
        self.assertEqual(x["plate_usd"], F("0.02"))
        self.assertEqual(x["part_usd"], F("0.005"))

    def test_two_clocks(self):
        x = cost("shared_setup")
        longer = cost("shared_setup", hours="3")
        self.assertEqual(x["labor_usd"], longer["labor_usd"])
        self.assertEqual(longer["wear_usd"] - x["wear_usd"], F("0.75"))
        self.assertEqual(longer["plate_usd"] - x["plate_usd"], F("0.775"))

    def test_fixed_plate(self):
        four = cost("shared_setup")
        two = cost("shared_setup", parts="2")
        self.assertEqual(two["plate_usd"], four["plate_usd"])
        self.assertEqual(two["part_usd"], 2 * four["part_usd"])
        self.assertEqual(display(two["part_usd"]), "5.03")


if __name__ == "__main__":
    unittest.main()

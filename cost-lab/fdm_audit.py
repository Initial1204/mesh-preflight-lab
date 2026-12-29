"""Audit FDM plate estimates from decimal CSV inputs. Python 3.9+, standard library."""

import argparse
import csv
from fractions import Fraction
from pathlib import Path
import re
import sys


# Each range gives a minimum, a maximum and a whole-number requirement.
FIELDS = {
    "grams": (Fraction(1, 1000), 100000, False),
    "usd_per_kg": (0, 100000, False),
    "extra_pct": (0, 100, False),
    "parts": (1, 10000, True),
    "hours": (0, 10000, True),
    "minutes": (0, 59, True),
    "watts": (0, 100000, False),
    "usd_per_kwh": (0, 1000, False),
    "labor_minutes": (0, 100000, False),
    "usd_per_labor_h": (0, 10000, False),
    "usd_per_machine_h": (0, 10000, False),
    "fail_pct": (0, 100, False),
    "failed_cost_pct": (0, 100, False),
}
INPUT = ["case", *FIELDS]
OUTPUT = [
    "case", "material_usd", "energy_usd", "labor_usd", "wear_usd",
    "plate_usd", "part_usd", "expected_plate_usd", "expected_part_usd",
]


def parse(row):
    """Parse decimal strings directly into rational numbers without binary floats."""
    values = {}
    for key, (low, high, whole) in FIELDS.items():
        text = row[key].strip()
        if not re.fullmatch(r"[0-9]{1,6}(?:\.[0-9]{1,9})?", text):
            raise ValueError(f"{key} must be an unsigned decimal with at most 9 fractional digits")
        x = Fraction(text)
        if not low <= x <= high or (whole and x.denominator != 1):
            kind = "whole number" if whole else "number"
            raise ValueError(f"{key} must be a {kind} from {low} to {high}")
        values[key] = x
    if not (values["hours"] or values["minutes"]):
        raise ValueError("print time must be at least one minute")
    if values["fail_pct"] == 100:
        raise ValueError("fail_pct must be below 100 to finish a plate")
    return values


def calculate(x):
    """Return exact costs for one finished plate and any retries needed to make it."""
    hours = x["hours"] + x["minutes"] / 60
    material = x["grams"] * (1 + x["extra_pct"] / 100) * x["usd_per_kg"] / 1000
    energy = hours * x["watts"] * x["usd_per_kwh"] / 1000
    labor = x["labor_minutes"] * x["usd_per_labor_h"] / 60
    wear = hours * x["usd_per_machine_h"]
    plate = material + energy + labor + wear
    p = x["fail_pct"] / 100
    failed_cost = plate * x["failed_cost_pct"] / 100
    expected = plate + failed_cost * p / (1 - p)
    return {
        "material_usd": material, "energy_usd": energy, "labor_usd": labor,
        "wear_usd": wear, "plate_usd": plate, "part_usd": plate / x["parts"],
        "expected_plate_usd": expected, "expected_part_usd": expected / x["parts"],
    }


def display(amount):
    """Round positive dollar amounts half up, flagging sub-half-cent charges."""
    cents = int(amount * 100 + Fraction(1, 2))
    if amount > 0 and cents == 0:
        return "<0.01"
    return f"{cents // 100}.{cents % 100:02}"


def rows(path, columns):
    with path.open(encoding="utf-8-sig", newline="") as src:
        reader = csv.DictReader(src)
        if reader.fieldnames != columns:
            raise ValueError(f"{path} requires columns {','.join(columns)}")
        seen = set()
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"{path} line {reader.line_num} has the wrong column count")
            case = row["case"]
            if not re.fullmatch(r"[a-zA-Z][a-zA-Z0-9_-]{0,63}", case) or case in seen:
                raise ValueError(f"{path} line {reader.line_num} has an invalid or duplicate case")
            seen.add(case)
            yield row
        if not seen:
            raise ValueError(f"{path} has no cases")


def audit(path):
    results = []
    for row in rows(path, INPUT):
        try:
            costs = calculate(parse(row))
        except ValueError as exc:
            raise ValueError(f"{path} case {row['case']} failed with {exc}") from exc
        results.append({"case": row["case"], **{k: display(v) for k, v in costs.items()}})
    return results


def check(results, path):
    reference = {row["case"]: row for row in rows(path, OUTPUT)}
    names = {row["case"] for row in results}
    if names != set(reference):
        raise ValueError(f"case names differ in {sorted(names.symmetric_difference(reference))}")
    for row in results:
        case = row["case"]
        for key in OUTPUT[1:]:
            wanted = reference[case][key]
            if wanted != row[key]:
                raise ValueError(f"{case} {key} expected {wanted}, got {row[key]}")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("input", type=Path, nargs="?", default=Path(__file__).with_name("plates.csv"))
    cli.add_argument("--check", type=Path, metavar="EXPECTED_CSV", help="test against saved amounts")
    args = cli.parse_args()
    try:
        results = audit(args.input)
        if args.check:
            check(results, args.check)
            print(f"Passed {len(results)} cases and {len(results) * (len(OUTPUT) - 1)} amounts.")
        else:
            writer = csv.DictWriter(sys.stdout, fieldnames=OUTPUT, lineterminator="\n")
            writer.writeheader()
            writer.writerows(results)
    except (OSError, ValueError, csv.Error) as exc:
        cli.error(str(exc))


if __name__ == "__main__":
    main()

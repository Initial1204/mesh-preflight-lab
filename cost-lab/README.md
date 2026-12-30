# Audit FDM plate costs in a batch

**AI STL Generator** · Technical exercise prepared with AI assistance

A slicer can report time for a whole build plate, while a shop worksheet asks for cost per part. Use this small offline audit to catch unit errors and double counting before moving figures into a worksheet. All 11 fixtures are synthetic. The USD rates are assumptions for testing.

## Reproduce the batch

Download this folder and open a terminal in it. Python 3.9 or newer is sufficient. All calculations run locally using the standard library.

```sh
python fdm_audit.py plates.csv
python fdm_audit.py plates.csv --check expected.csv
python -m unittest -v
```

The first command prints a CSV. The second compares the eight displayed amounts per case against [expected.csv](expected.csv), matching by case name. A clean run prints `Passed 11 cases and 88 amounts.` A mismatch returns a nonzero exit code and identifies the case and field. The unit tests also check exact values before rounding.

## Check one plate by hand

For a finished piece, compare the [order and uniform unit pricing rules](order-pricing.md).

Use `workshop` in [plates.csv](plates.csv). Enter the following assumptions into the [3D printing cost calculator](https://aistlgenerator.net/3d-printing-cost-calculator) to compare its six displayed amounts with the local audit. The two retry columns belong to the offline model.

| Cost | Inputs for one plate | USD |
|---|---|---:|
| Filament | 250 g × 1.20 × $22/kg ÷ 1,000 | 6.60 |
| Electricity | 1.25 h × 200 W × $0.32/kWh ÷ 1,000 | 0.08 |
| Labor | 12 min × $15/h ÷ 60 | 3.00 |
| Wear | 1.25 h × $0.80/h | 1.00 |
| Plate | Sum of the four costs | 10.68 |
| Part | One plate divided by four identical finished parts | 2.67 |

If the time reads 1 h 15 min, enter `1` and `15` separately. Writing 1.15 decimal hours would lose six minutes of runtime.

## Run your own cases

Copy `plates.csv` to `mine.csv`. Keep the header in the same order. Use one row per plate.

- Start each unique `case` with a letter. Use ASCII letters, digits, underscores or hyphens, up to 64 characters.
- Enter unsigned decimals using a period and up to nine fractional digits. Include a leading zero for values below one. Use zero for unused costs.
- Enter positive grams for the whole plate, an integer `parts` count and whole hours and minutes. The minimum print time is one minute.
- Set `extra_pct` to zero when all waste is already in the slicer total. Enter `20` for 20%.
- Set `fail_pct` to zero for a single pass. See the [retry exercise](failure-model.md) for the two failure inputs and the [allocation tests](rounding-and-allocation.md) for cent rounding.

Run `python fdm_audit.py mine.csv`. A positive cost below half a cent appears as `<0.01`. Treat that field as display text. The script keeps exact fractions internally.

**Exercise.** Change only `workshop` to 1 h 45 min. At the same rates, the extra half hour costs $0.032 in energy and $0.40 in wear. Verify a displayed $11.11 per plate and $2.78 per part. If labor also increased, check which clock your worksheet uses.

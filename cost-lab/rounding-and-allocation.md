# Test rounding, machine wear and shared labor

**AI STL Generator** · Unit test walkthrough prepared with AI assistance

A plate estimate can disagree with a worksheet by a cent because one of them rounded too early. A larger gap often starts with two clocks. This exercise isolates both effects with synthetic test inputs.

Run the four focused tests from this folder.

```sh
python -m unittest -v test_fdm_audit.Allocation
```

## A half-cent at four different stages

Use `four_ties` from [plates.csv](plates.csv) in the [3D printing cost calculator](https://aistlgenerator.net/3d-printing-cost-calculator). Enter four parts, no extra filament and a runtime of 0 h 30 min. Each row below contributes exactly half a cent.

| Component | Inputs | Exact USD | Displayed USD |
|---|---|---:|---:|
| Material | 1 g at $5/kg | 0.005 | 0.01 |
| Power | 100 W for 0.5 h at $0.10/kWh | 0.005 | 0.01 |
| Hands-on labor | 0.5 min at $0.60/h | 0.005 | 0.01 |
| Machine wear | 0.5 h at $0.01/h | 0.005 | 0.01 |

`test_add_before_rounding` expects a $0.02 plate. Adding the rounded rows would give $0.04. The average is exactly $0.005 per part, displayed as $0.01. Keep the original total when estimating a batch.

`test_half_cent` uses 1,000 g at $1.005/kg, two parts and zero other costs. The plate displays $1.01. Dividing the exact $1.005 by two yields $0.5025, displayed as $0.50. Dividing the already rounded $1.01 by two would give $0.505 and round up again.

The audit parses decimal strings into exact fractions. For a nonnegative amount, multiply by 100, add one half and take the integer part to get cents. An amount greater than zero that would display as zero gets a `<0.01` marker.

## Test each clock independently

The `shared_setup` fixture uses 100 g at $25/kg with no extra material, four parts, two hours at 100 W and $0.25/kWh, 15 minutes of labor at $24/h and wear of $0.75/h. The baseline is $2.50 in filament, $0.05 in electricity, $6.00 in labor and $1.50 in wear.

| Change from baseline | Exact plate USD | Displayed part USD |
|---|---:|---:|
| None | 10.05 | 2.51 |
| Increase runtime to three hours | 10.825 | 2.71 |
| Allocate the same plate across two usable parts | 10.05 | 5.03 |

`test_two_clocks` holds labor constant while electricity and wear rise by a combined $0.775. `test_fixed_plate` changes only the divisor. This models two rejected parts from an otherwise finished build.

**Exercise.** Copy `shared_setup` into a separate CSV with the same header. Increase only `labor_minutes` from 15 to 18. Run `python fdm_audit.py mine.csv`. Verify that labor rises by $1.20, wear stays at $1.50 and the result is $11.25 per plate or $2.81 per part.

For a worksheet that must allocate whole cents exactly, try `three_parts`. One $1.00 plate can be split into $0.34, $0.33 and $0.33. The calculator reports the average. The worksheet must decide which row receives the extra cent.

# How much does a failed plate add to the next good one?

**AI STL Generator** · Reliability exercise prepared with AI assistance

Two printers can lose one attempt in five and still have different material bills. A first-layer failure usually consumes a different share of the job than a failure in the last layer. This exercise separates how often a print fails from how much each failure costs. All probabilities and rates below are hypothetical.

## Establish a successful run

Use the [3D printing cost calculator](https://aistlgenerator.net/3d-printing-cost-calculator) to reproduce the successful run shared by `early_failure` and `late_failure` in [plates.csv](plates.csv). Set 250 g of filament at $20/kg, zero extra material, two parts, two hours and zero minutes. Use 250 W at $0.20/kWh, six hands-on minutes at $19/h and $0.50 per machine hour.

Filament costs $5.00, power $0.10, labor $1.90 and wear $1.00. Save the resulting $8.00 per plate as `C`. Keep the extra filament setting at zero throughout this experiment. That setting only changes material use within a run.

## Calculate expected spending

Assume each attempt independently fails with probability `p`. Keep retrying the whole plate until one succeeds. Let `F` be the average cost of a failed attempt, including cleanup when applicable. For the CSV, `fail_pct` is 100 times `p`, and `failed_cost_pct` is 100 times `F/C` for positive `C`. This exercise permits failed costs from zero through the full successful cost.

On the first attempt, success costs `C`. Failure costs `F` and puts you back at the start. If `E` is total expected spending, the two branches give

```text
E = (1 − p) × C + p × (F + E)
E = C + F × p / (1 − p)
```

| Case | Failure probability | Failed run | Expected plate | Expected part |
|---|---:|---:|---:|---:|
| No retry risk | 0% | $8.00 | $8.00 | $4.00 |
| Early loss | 20% | $2.00 | $8.50 | $4.25 |
| Late loss | 20% | $8.00 | $10.00 | $5.00 |
| Stress test | 99% | $8.00 | $800.00 | $400.00 |

At 20%, expected failures per success equal 0.20 ÷ 0.80, or 0.25. Adding 20% to $8 gives $9.60 and misses repeated failures in the full-loss case.

## Verify without simulation

Run `python -m unittest -v test_fdm_audit.FailureModel` from this folder. The independent check adds the expected loss from each of the first 12 possible failures. Failure number `n` occurs with probability `p` raised to power `n`. For the early-loss example, the uncounted tail equals `2 × 0.2^13 / 0.8` dollars, below one millionth of a dollar. The test restores that tail and checks for exact equality.

**Exercise.** Copy the early-loss row to a new CSV with the original header. Change `fail_pct` to 25 and `failed_cost_pct` to 50. Run `python fdm_audit.py mine.csv`. Expect $9.33 per finished plate and $4.67 per part. Set `fail_pct` to 100 and confirm the audit rejects a plate that can never succeed.

Use failed attempts divided by all attempts to estimate `p` from a print log. Keep a separate record of what each failure actually consumed. If retries stop after a fixed count, defects persist between attempts, or some parts survive a failed plate, model those outcomes separately.

[Mesh preflight lab](../README.md)  /  [Case index](README.md)  /  16

# Can four plates finish in ten hours?

An 80-minute estimate took 92 minutes of active printing. The next batch uses the same profile. A ten-hour shift includes warm-up and every plate change.

**Sample** · [queue.csv](samples/queue.csv) · Use the raw download button on the file page.

## Try it

Enter the first CSV row and compare with the second. Use 120 minutes per new plate, six minutes of heating per plate and nine minutes between plates. Assume warm-up is excluded from both calibration times.

**Optional browser tool** · [Plan a single-printer queue](https://aistlgenerator.net/3d-print-time-calculator?utm_source=github&utm_medium=referral&utm_campaign=preflight_bench&utm_content=queue)

## Reference result

The factor is 92 / 80 = 1.15. Each plate needs 138 minutes of printing. Four plates take 552 + 24 + 27 = **603 minutes**, three minutes beyond the shift. Three take 414 + 18 + 18 = **450 minutes**.

## How to read the difference

The fourth plate costs 153 minutes because it adds a changeover too. Count one fewer swap than plates. A job that ends exactly at closing also leaves no time to unload.

---

A synthetic exercise from AI STL Generator, prepared with AI assistance. The linked tool is ours. [Check the source data offline](README.md#offline-checks).

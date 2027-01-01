[Mesh preflight lab](../README.md)  /  [Case index](README.md)  /  17

# How seven grams change a spool decision

Two reels weigh 412 g each on the scale. Their empty cores differ by 7 g. Each job needs 27 m including purge and support. Keep a 12 g reserve.

**Sample** · [reels.csv](samples/reels.csv) · Use the raw download button on the file page.

## Try it

Compare the rows with diameter fixed at 1.75 mm and density fixed at 1.24 g/cm³. Record usable mass and complete jobs. Keep full precision until the final division.

**Optional browser tool** · [Estimate complete jobs per spool](https://aistlgenerator.net/3d-printer-filament-calculator?utm_source=github&utm_medium=referral&utm_campaign=preflight_bench&utm_content=reels)

## Reference result

One job consumes π × 0.875² × 27 × 1.24 = **80.529 g**. Two require 161.058 g. A 235 g core leaves **165 g**, enough for two. A 242 g core leaves **158 g**, enough for one.

## How to read the difference

The heavier core misses the second job by about 3.06 g after reserve. If core weight is uncertain, weigh an empty matching reel. Do not count a fractional job as finished inventory.

---

A synthetic exercise from AI STL Generator, prepared with AI assistance. The linked tool is ours. [Check the source data offline](README.md#offline-checks).

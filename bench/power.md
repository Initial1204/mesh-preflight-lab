[Mesh preflight lab](../README.md)  /  [Case index](README.md)  /  18

# Compare idle time with a heating cycle

The heater draws 360 W for five minutes. After a two-hour print at 90 W the machine idles at 12 W. When does the idle period consume as much energy as heating?

**Sample** · [power.csv](samples/power.csv) · Use the raw download button on the file page.

## Try it

Use the two CSV rows to compare 180 minutes of idle time with 15 minutes. Keep 40 jobs per month and a hypothetical electricity rate of $0.25 per kWh.

**Optional browser tool** · [Split energy use by phase](https://aistlgenerator.net/3d-printer-electricity-cost-calculator?utm_source=github&utm_medium=referral&utm_campaign=preflight_bench&utm_content=power)

## Reference result

Heating takes **30 Wh**, which equals **150 minutes** of idle time. Printing takes 180 Wh. The two cases total 246 and 213 Wh per job. Across 40 jobs the difference is **1.32 kWh**, or **$0.33**.

## How to read the difference

Rounding each job to cents before multiplying can hide the difference. Compare monthly energy first. Keep heating separate from run power only when the meter readings cover separate intervals.

---

A synthetic exercise from AI STL Generator, prepared with AI assistance. The linked tool is ours. [Check the source data offline](README.md#offline-checks).

[Mesh preflight lab](../README.md)  /  [Case index](README.md)  /  12

# Read a backlit panel with a stripe target

Four columns share the same pitch but transmit light through successively wider bands. This separates stripe width from changes in gray level.

**Sample** · [light.png](samples/light.png) · Use the raw download button on the file page.

![Read a backlit panel with a stripe target input](samples/light.png)

## Try it

Set the width to 80 mm, thin limit to 0.8 mm and thick limit to 3 mm. Compare the geometric preview to the estimated backlight. Look for ten bright bands per column.

**Optional browser tool** · [Set thin and thick limits](https://aistlgenerator.net/lithophane-maker?utm_source=github&utm_medium=referral&utm_campaign=preflight_bench&utm_content=light)

## Reference result

Each 20-pixel repeat occupies **4 mm** on the panel. The white bands are 2, 4, 8 and 12 pixels tall, giving nominal widths of **0.4, 0.8, 1.6 and 2.4 mm**. White should be at the thin end.

## How to read the difference

If the narrowest stripe vanishes in the mesh, inspect sampling. If it survives slicing but disappears under light, compare material and lighting with a wider stripe on the same panel. The preview cannot predict exact optical transmission.

---

A synthetic exercise from AI STL Generator, prepared with AI assistance. The linked tool is ours. [Check the source data offline](README.md#offline-checks).

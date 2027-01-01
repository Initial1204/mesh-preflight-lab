[Mesh preflight lab](../README.md)  /  [Case index](README.md)  /  05

# Count four fins stored as one mesh

This file has one object definition and four build entries. A converter that walks only the resources section will leave three fins behind.

**Sample** · [comb.3mf](samples/comb.3mf) · Use the raw download button on the file page.

## Try it

Export all build items as one STL at original scale. Slice through Z = 4 mm. Count the islands and measure the space between fins. The pieces are deliberately disconnected.

**Optional browser tool** · [Export the complete 3MF build](https://aistlgenerator.net/3mf-to-stl?utm_source=github&utm_medium=referral&utm_campaign=preflight_bench&utm_content=comb)

## Reference result

Each fin is 4 × 16 × 8 mm. Left edges start at X = 0, 11, 22 and 33 mm. Expect **four islands**, **three 7 mm gaps** and a **37 mm** span. The combined volume is 4 × 512 = 2,048 mm³.

## How to read the difference

A single 4 mm span suggests a lost placement or stacked copies. Four touching pieces suggest that a packing operation moved them. Disable automatic arrangement when checking this file.

---

A synthetic exercise from AI STL Generator, prepared with AI assistance. The linked tool is ours. [Check the source data offline](README.md#offline-checks).

[Mesh preflight lab](../README.md)  /  [Case index](README.md)  /  04

# Recover inches from a fractional spacer

An unlabeled spacer measures 1.25 × 0.625 × 0.125 in STL coordinates. Its drawing specifies a thickness of one eighth of an inch. Use that dimension to establish scale.

**Sample** · [imperial.stl](samples/imperial.stl) · Use the raw download button on the file page.

## Try it

Choose inches as the original units and save a 3MF. For an independent check, open the new archive with a ZIP reader and inspect the model unit and vertex extrema in the XML.

**Optional browser tool** · [Package the spacer in millimeters](https://aistlgenerator.net/stl-to-3mf?utm_source=github&utm_medium=referral&utm_campaign=preflight_bench&utm_content=imperial)

## Reference result

Multiplying each span by 25.4 gives **31.75 × 15.875 × 3.175 mm**. The narrow axis matches the drawing. The result should carry millimeter units.

## How to read the difference

A length of 1.25 mm means the source was interpreted as millimeters. A length of 806.45 mm means the conversion happened twice. Save the drawing alongside the original.

---

A synthetic exercise from AI STL Generator, prepared with AI assistance. The linked tool is ours. [Check the source data offline](README.md#offline-checks).

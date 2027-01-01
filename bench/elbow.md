[Mesh preflight lab](../README.md)  /  [Case index](README.md)  /  01

# Measure an L bracket with a missing corner

Two parts with the same bounding box can enclose very different volumes. How much of a 30 × 20 × 6 mm block is left after cutting a corner away?

**Sample** · [elbow.stl](samples/elbow.stl) · Use the raw download button on the file page.

## Try it

View the mesh down the Z axis. Measure the rectangular notch, then record the bounding dimensions, surface area and enclosed volume. Leave infill out of this calculation.

**Optional browser tool** · [Inspect the bracket in STL Viewer](https://aistlgenerator.net/stl-viewer?utm_source=github&utm_medium=referral&utm_campaign=preflight_bench&utm_content=elbow)

## Reference result

The notch is 18 × 12 mm in plan. Subtract 216 from 600 to get **384 mm²**. Extruding 6 mm gives **2,304 mm³**, or 64% of the enclosing box. The perimeter stays at 100 mm, so both caps and the vertical faces total **1,368 mm²**.

## How to read the difference

A value of 3,600 mm³ describes the enclosing box. If dimensions agree but volume differs, inspect the inside corner and check for open boundaries. Filament usage also depends on how the slicer fills the shape.

---

A synthetic exercise from AI STL Generator, prepared with AI assistance. The linked tool is ours. [Check the source data offline](README.md#offline-checks).

[Mesh preflight lab](../README.md)  /  [Case index](README.md)  /  03

# Fit a tapered foot into a 25 mm recess

The upper face measures 20 × 12 mm. The foot flares to 32 × 24 mm at the bed. Which measurement controls the fit if the recess is 25 mm wide and you want 0.5 mm on each side?

**Sample** · [taper.stl](samples/taper.stl) · Use the raw download button on the file page.

## Try it

Use the widest edge at the bottom. Subtract both clearances. Divide by the starting width and apply that factor to the original height of 16 mm. Export a copy and measure both ends.

**Optional browser tool** · [Resize the tapered STL by height](https://aistlgenerator.net/stl-resizer?utm_source=github&utm_medium=referral&utm_campaign=preflight_bench&utm_content=taper)

## Reference result

The target width is 24 mm. A **0.75** scale factor gives a **12 mm** height and an 18 mm base depth. The top becomes 15 × 9 mm. The two horizontal shoulders each shrink from 6 to 4.5 mm.

## How to read the difference

Entering 24 as the height enlarges the foot to 48 mm wide. If the base must shrink while the top stays fixed, edit the profile in CAD. Uniform scaling changes both ends.

---

A synthetic exercise from AI STL Generator, prepared with AI assistance. The linked tool is ours. [Check the source data offline](README.md#offline-checks).

[Mesh preflight lab](../README.md)  /  [Case index](README.md)  /  08

# Check the volume of a stepped vector profile

This single contour tests triangulation at two inward corners. Predict the volume before opening a mesh viewer.

**Sample** · [stair.svg](samples/stair.svg) · Use the raw download button on the file page.

![Check the volume of a stepped vector profile input](samples/stair.svg)

## Try it

Keep the drawing 60 mm wide and extrude it 3 mm. In a top view, check the three steps and both inward corners. Compare the solid volume with the strip calculation below.

**Optional browser tool** · [Extrude the filled SVG](https://aistlgenerator.net/svg-to-stl?utm_source=github&utm_medium=referral&utm_campaign=preflight_bench&utm_content=stair)

## Reference result

Split the contour into horizontal strips. Their areas are 60 × 10, 40 × 15 and 20 × 15 mm². Together they cover **1,500 mm²**, so the volume is **4,500 mm³**. The bounding box is 60 × 40 × 3 mm.

## How to read the difference

A solid rectangle would give 7,200 mm³. A smaller excess can indicate a diagonal across a concave corner. Inspect cap triangles if the outline looks right from only one side.

---

A synthetic exercise from AI STL Generator, prepared with AI assistance. The linked tool is ours. [Check the source data offline](README.md#offline-checks).

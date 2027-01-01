[Mesh preflight lab](../README.md)  /  [Case index](README.md)  /  13

# Protect a ring hole when resizing a tag

The artwork must shrink from 60 mm to 45 mm while the hardware stays the same. Compare regenerating the tab with scaling the entire exported mesh.

**Sample** · [arrow.png](samples/arrow.png) · Use the raw download button on the file page.

![Protect a ring hole when resizing a tag input](samples/arrow.png)

## Try it

Make a tag with a 5 mm hole and a 2 mm rim. Regenerate at 45 mm with the same ring settings. Separately scale the first export to 75% in your slicer. Compare the two openings from above.

**Optional browser tool** · [Add a ring to the arrow](https://aistlgenerator.net/stl-keychain-generator?utm_source=github&utm_medium=referral&utm_campaign=preflight_bench&utm_content=arrow)

## Reference result

The regenerated opening targets **5 mm** with a **9 mm** outside diameter. Uniform scaling gives a **3.75 mm** hole and **1.5 mm** rim. A 4 mm pin clears only the first nominal opening.

## How to read the difference

Check that the opening continues through the bottom layers. Measure a printed test piece for real hardware because extrusion and first-layer expansion can reduce clearance.

---

A synthetic exercise from AI STL Generator, prepared with AI assistance. The linked tool is ours. [Check the source data offline](README.md#offline-checks).

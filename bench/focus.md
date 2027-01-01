[Mesh preflight lab](../README.md)  /  [Case index](README.md)  /  15

# Track fine relief ridges from pixels to paths

Five dark ridges test how a narrow feature survives conversion and slicing. The source is intentionally simple so that a missing ridge can be located by width.

**Sample** · [focus.png](samples/focus.png) · Use the raw download button on the file page.

![Track fine relief ridges from pixels to paths input](samples/focus.png)

## Try it

Select free relief, raise dark areas and use a 72 mm width with 2 mm depth. Inspect the center cross section of the STL and then the layer paths above the backing. Repeat at 144 mm.

**Optional browser tool** · [Try the free relief mode](https://aistlgenerator.net/photo-to-stl?utm_source=github&utm_medium=referral&utm_campaign=preflight_bench&utm_content=focus)

## Reference result

With a 360-pixel canvas, nominal widths are **0.4, 0.8, 1.6, 3.2 and 6.4 mm** at the first size. They double in the second test. The five centerlines remain 72 source pixels apart.

## How to read the difference

If the first ridge is absent from the STL, enlarging that mesh cannot restore it. If the ridge exists in the STL but has no toolpath, compare line width and thin-feature handling. Record each stage separately.

---

A synthetic exercise from AI STL Generator, prepared with AI assistance. The linked tool is ours. [Check the source data offline](README.md#offline-checks).

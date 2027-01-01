[Mesh preflight lab](../README.md)  /  [Case index](README.md)  /  10

# Read line contrast independently of stroke width

Missing pencil marks can be too pale for a threshold or too fine for a sampling grid. This chart varies contrast down the page and stroke thickness across it.

**Sample** · [ink.png](samples/ink.png) · Use the raw download button on the file page.

![Read line contrast independently of stroke width input](samples/ink.png)

## Try it

Select dark lines and zero smoothing. Compare thresholds of 128 and 180 at the same width. Inspect thick strokes on the right first. Repeat at twice the physical width and compare sliced paths.

**Optional browser tool** · [Tune the drawing threshold](https://aistlgenerator.net/drawing-to-stl?utm_source=github&utm_medium=referral&utm_campaign=preflight_bench&utm_content=ink)

## Reference result

The source intensities are 36, 92, 148 and 204. A cutoff of 128 keeps the first **two rows**. At 180 the **third row** joins them. Strokes are 3, 6, 12 and 24 pixels thick.

## How to read the difference

If a whole row appears after raising the threshold, contrast was limiting it. If only thin strokes disappear in the slicer, compare the mesh with the sliced paths before changing contrast again.

---

A synthetic exercise from AI STL Generator, prepared with AI assistance. The linked tool is ours. [Check the source data offline](README.md#offline-checks).

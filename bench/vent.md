[Mesh preflight lab](../README.md)  /  [Case index](README.md)  /  07

# Separate a through hole from an open slot

Two windows have identical dimensions. A narrow channel connects just one to the outside. How many enclosed holes should survive tracing?

**Sample** · [vent.png](samples/vent.png) · Use the raw download button on the file page.

![Separate a through hole from an open slot input](samples/vent.png)

## Try it

Select opaque artwork at a threshold of 128. Set the silhouette width to 52 mm. Look at the upper edge of the right window before exporting. Inspect a middle layer.

**Optional browser tool** · [Trace the transparent PNG](https://aistlgenerator.net/png-to-stl?utm_source=github&utm_medium=referral&utm_campaign=preflight_bench&utm_content=vent)

## Reference result

The opaque span is 260 pixels. At 0.2 mm per source pixel the channel is **2 mm** wide. The left window forms **one enclosed hole**. The right window belongs to the outer contour. The material forms one piece.

## How to read the difference

Two holes indicate that the channel has closed. Zero holes suggest a lost inner loop or the wrong mask. Measure the silhouette separately from the 300-pixel canvas.

---

A synthetic exercise from AI STL Generator, prepared with AI assistance. The linked tool is ours. [Check the source data offline](README.md#offline-checks).

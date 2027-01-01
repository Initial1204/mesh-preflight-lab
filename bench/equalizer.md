[Mesh preflight lab](../README.md)  /  [Case index](README.md)  /  09

# Keep five separate logo bars on one backing

Five bars float on a transparent background. The goal is to lift the badge as a single piece while keeping the bars visually distinct.

**Sample** · [equalizer.png](samples/equalizer.png) · Use the raw download button on the file page.

![Keep five separate logo bars on one backing input](samples/equalizer.png)

## Try it

Select opaque pixels. Use a 64 mm width, 1.6 mm base and 0.8 mm rise with smoothing off. Inspect cuts at 0.8 mm and 2.0 mm above the bed.

**Optional browser tool** · [Make a raised logo badge](https://aistlgenerator.net/logo-to-stl?utm_source=github&utm_medium=referral&utm_campaign=preflight_bench&utm_content=equalizer)

## Reference result

Below the relief, look for **one continuous backing**. Above it, look for **five separate raised regions**. Each bar is 40 pixels wide with 18 clear pixels between neighbors. The tallest is in the center.

## How to read the difference

Five disconnected pieces all the way down mean the backing is missing. A solid rectangle on top can result from flattening transparency before selecting opaque pixels. Inspect the source alpha channel.

---

A synthetic exercise from AI STL Generator, prepared with AI assistance. The linked tool is ours. [Check the source data offline](README.md#offline-checks).

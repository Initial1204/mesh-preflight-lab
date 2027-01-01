[Mesh preflight lab](../README.md)  /  [Case index](README.md)  /  11

# Measure JPEG noise before it becomes texture

A flat background can acquire tiny ridges beside high-contrast edges. Compare this deliberately compressed file with its [lossless master](samples/bars.png). Both use the same grid of 320 × 200 pixels.

**Sample** · [bars.jpg](samples/bars.jpg) · Use the raw download button on the file page.

![Measure JPEG noise before it becomes texture input](samples/bars.jpg)

## Try it

Open the JPEG in continuous tones with smoothing off. Check the pale area beside the first bar. Try smoothing at 1 px. Repeat with the PNG at the same scale. Compare the boundary of the center disk.

**Optional browser tool** · [Compare JPEG relief settings](https://aistlgenerator.net/jpg-to-stl?utm_source=github&utm_medium=referral&utm_campaign=preflight_bench&utm_content=bars)

## Reference result

With Pillow 13 the largest absolute change was **83 gray levels**. Of 64,000 pixels, **3,130** changed by at least 10 levels. On a linear 2 mm rise, ten levels correspond to about 0.078 mm before any resampling.

## How to read the difference

Decoders may differ slightly. If smoothing also eats the narrow bars, start from the PNG. Saving a previously compressed image as PNG preserves the existing noise.

---

A synthetic exercise from AI STL Generator, prepared with AI assistance. The linked tool is ours. [Check the source data offline](README.md#offline-checks).

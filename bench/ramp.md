[Mesh preflight lab](../README.md)  /  [Case index](README.md)  /  14

# Find the midpoint on a curved height ramp

The top half of this image sweeps from black to white. The lower half has a constant value of 128. Comparing the two halves reveals what happens to midtones.

**Sample** · [ramp.png](samples/ramp.png) · Use the raw download button on the file page.

![Find the midpoint on a curved height ramp input](samples/ramp.png)

## Try it

Use a 2 mm base and 4 mm rise. Keep dark-pixel inversion off. Compare gamma 1 and gamma 2. Measure total thickness on the flat half, away from the seam.

**Optional browser tool** · [Adjust image gamma](https://aistlgenerator.net/image-to-stl?utm_source=github&utm_medium=referral&utm_campaign=preflight_bench&utm_content=ramp)

## Reference result

Use the formula 2 + 4 × (128 / 255)^gamma. At gamma 1 the thickness is **4.008 mm**. At gamma 2 it is **3.008 mm**. Both endpoints stay at 2 and 6 mm.

## How to read the difference

If black and white swap heights, check inversion. If all heights move equally, check the base. Gamma mainly moves the interior of the ramp and leaves the end values fixed.

---

A synthetic exercise from AI STL Generator, prepared with AI assistance. The linked tool is ours. [Check the source data offline](README.md#offline-checks).

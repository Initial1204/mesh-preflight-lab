[Mesh preflight lab](../README.md)  /  [Case index](README.md)  /  02

# Find a repeated roof on a closed box

The top of this 18 × 14 × 7 mm box appears twice, with both copies facing the same way. Can cleanup remove the extra sheet without changing the outline?

**Sample** · [double-skin.stl](samples/double-skin.stl) · Use the raw download button on the file page.

## Try it

Count triangles before repair. Run duplicate removal and save a copy. Reopen the result, inspect the roof and measure the bounds.

**Optional browser tool** · [Inspect and clean the STL](https://aistlgenerator.net/stl-repair?utm_source=github&utm_medium=referral&utm_campaign=preflight_bench&utm_content=double-skin)

## Reference result

The input has **14 triangles** and **12 unique faces**. Each roof edge touches three triangles. Its diagonal touches four. Removing the two duplicates restores two faces per edge. The cleaned volume is **1,764 mm³**.

## How to read the difference

Zero open edges can coexist with a repeated face. Counting edges used only once misses this fault. If an exporter retriangulates the surface, check edge incidence and volume before relying on triangle count.

---

A synthetic exercise from AI STL Generator, prepared with AI assistance. The linked tool is ours. [Check the source data offline](README.md#offline-checks).

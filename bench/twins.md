[Mesh preflight lab](../README.md)  /  [Case index](README.md)  /  06

# Trace a parent transform through a GLB scene

One parent node stretches two children along X. The second child has its own translation. Does the parent act on the distance between the blocks as well as their widths?

**Sample** · [twins.glb](samples/twins.glb) · Use the raw download button on the file page.

## Try it

Import both blocks. Inspect the scene from above and compare the gap with one block width. If the tool normalizes size on import, measure the ratio first.

**Optional browser tool** · [Convert the twin blocks to STL](https://aistlgenerator.net/glb-to-stl?utm_source=github&utm_medium=referral&utm_campaign=preflight_bench&utm_content=twins)

## Reference result

Each local block spans 0.03 m along X. The second starts 0.04 m away. Under a parent scale of two, block width becomes **60 mm**, the second origin moves to **80 mm**, and the gap is **20 mm**. The total span is **140 mm**. The gap is one third of a block width at every uniform scale.

## How to read the difference

Overlap can mean that vertices were scaled while translation stayed in local space. Blocks at half size with the correct ratio suggest a lost parent scale or a later uniform resize.

---

A synthetic exercise from AI STL Generator, prepared with AI assistance. The linked tool is ours. [Check the source data offline](README.md#offline-checks).

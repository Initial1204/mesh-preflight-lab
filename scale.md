# Fit a block into a 24 mm space

The [test block](fixtures/block.stl) spans 30, 12 and 20 units along X, Y and Z. Interpret them as millimeters. Suppose your resizing control only accepts height.

Compute the ratio first: 24 / 30 = **0.8**. Multiply the existing height by that ratio to get 16 mm. Enter 16 in [the height control](https://aistlgenerator.net/stl-resizer), save a separate STL and run `python audit.py exported.stl`.

| Axis | Before | Expected after |
|---|---:|---:|
| X | 30 | 24 |
| Y | 12 | 9.6 |
| Z | 20 | 16 |

Allow 0.01 mm for this numerical comparison. A 24 mm *height* gives a 36 mm width. A width of 19.2 mm means you may have applied the 0.8 factor twice. Check the bounding box after import into the slicer as well.

A part exactly 24 mm wide leaves zero clearance in a 24 mm opening. Decide a fit tolerance separately. Uniform scaling also shrinks wall thickness, holes and mating features.

[Back to the lab](README.md)

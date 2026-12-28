# Test whether GLB export applies node scale

The mesh in [stretch.glb](fixtures/stretch.glb) measures 0.03 × 0.01 × 0.012 m in local coordinates. Its scene node scales Y by two. A converter that reads the vertex buffer alone will miss that change.

Open the file in [the GLB preview](https://aistlgenerator.net/glb-to-stl). Choose **40 mm** height and export. Inspect it with `python audit.py exported.stl`. The expected Z-up STL spans 60 × 24 × 40 mm for a Y-up to Z-up rotation about X.

| Calculation | Width | Depth | Height |
|---|---:|---:|---:|
| After scene transform, in mm | 30 | 12 | 20 |
| Uniform scale to 40 mm | 60 | 24 | 40 |
| If node scale was ignored | 120 | 48 | 40 |

The height control can make both outputs look correct from the front at a glance. Compare all three numbers. Other importers may put a different axis along X, so check orientation before diagnosing a scale bug.

[Back to the lab](README.md)

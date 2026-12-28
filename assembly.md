# The missing 12.7 mm gap

[pair.3mf](fixtures/pair.3mf) deliberately uses inches. It stores a foot at the origin and a tall post translated 1.5 inches along X. The foot ends at X = 1.0 inch. Between them is 0.5 inch of air.

Use [the part picker](https://aistlgenerator.net/3mf-to-stl) or another importer that exposes build items. Save Foot, Post and All parts separately at original size. Check the exported **spans** using `python audit.py` with each path. Translating a selected part to the center is fine.

| Selection | X (mm) | Y (mm) | Z (mm) | Triangles |
|---|---:|---:|---:|---:|
| Foot | 25.4 | 12.7 | 6.35 | 12 |
| Post | 6.35 | 6.35 | 19.05 | 12 |
| All | 44.45 | 12.7 | 19.05 | 24 |

The sum of the individual widths is 31.75 mm. The assembly extends to (1.5 + 0.25) × 25.4 = 44.45 mm. A 25.4 mm combined span with 24 triangles suggests the translation got lost. A 1.75 mm span suggests a unit problem. Disable auto-arrange while checking placement.

Keep the original 3MF. Its named objects and units are useful even when all you need today is a single STL.

[Back to the lab](README.md)

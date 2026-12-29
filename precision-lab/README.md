# A 0.25 mm wall that disappears before slicing

AI STL Generator · A reproducible binary STL precision test, prepared with AI assistance.

A CAD model contains a 0.25 × 8 × 4 mm rectangular prism. The origin changes as parts move around an assembly. Can that change the dimensions of an exported file? Run `python precision.py` in a copy of this directory to regenerate the five specimens and [observed counts](observed.csv) using the Python standard library. The script reads the bytes back from disk before counting vertices.

## A translation experiment

Download the three meshes below. Use a mesh inspector that exposes the original coordinates or our [STL Viewer](https://aistlgenerator.net/stl-viewer). Read X and the degenerate face count before judging the preview. A camera that zooms automatically will make a flat rectangle look quite plausible.

| Mesh | Left plane X | Right plane X before writing | X span on disk | Collapsed triangles |
| --- | ---: | ---: | ---: | ---: |
| [Local](local.stl) | 0 | 0.25 | 0.25 | 0 |
| [At the limit](limit.stl) | 2,097,152 | 2,097,152.25 | 0.25 | 0 |
| [Width lost](lost.stl) | 4,194,304 | 4,194,304.25 | 0 | 8 |

A normalized binary32 value around 2^e has neighboring values spaced 2^(e−23) apart within that bin. At 2^21 the spacing is 0.25. At 2^22 it doubles to 0.5. Adding 0.25 puts the upper coordinate exactly halfway between two representable values. With nearest-even rounding the two planes become identical.

The number of stored faces is still twelve. Four triangles remain across the coincident end faces, and eight lose at least one distinct vertex. The remaining edge incidence counts can look fine even though the solid has lost every cubic millimeter. The generator defines a collapsed triangle narrowly as one with repeated vertices. General collinear points require a cross-product test too.

## What to change

Move the source part close to its local origin **before** exporting. Translating the damaged file afterward cannot restore deleted detail. Preserve any assembly translation separately. The exaggerated offsets here make the rounding easy to observe. They are synthetic stress tests, not a claim about typical part dimensions.

Try the [edge diagnostics](edge-incidence.md) if the width looks right but the mesh has a crack. For a model with preserved geometry but uncertain units, follow the [scale check](unit-cube.md).

# One image, three different STL sections

Measured by AI STL Generator using our own browser tools. These are digital measurements of downloaded meshes. No printer or photometer was used.

The same opaque black pixel produced a **3 mm light-blocking region**, a **1.6 mm relief base** and a **3 mm solid cutout**. A fully transparent black pixel yielded 0.8 mm, 4.6 mm and an empty cell respectively. To check which conversion fits a design, inspect both the polarity and the treatment of transparency.

## Reproduce the exports

We fed [the same 192 × 96 PNG](gray-alpha.png) to the locally built pages in Chrome 159.0.8154.113. The width was 96 mm throughout. These are the controls for reproducing the test.

| Tool | Settings | Saved file |
| --- | --- | --- |
| [Lithophane Maker](https://aistlgenerator.net/lithophane-maker) | Thin 0.8 mm, thick 3 mm | `lithophane.stl` |
| [Photo to STL](https://aistlgenerator.net/photo-to-stl#relief) | Free relief, depth 3 mm, raise light areas | `relief.stl` |
| [PNG to STL](https://aistlgenerator.net/png-to-stl) | Dark artwork, threshold 128, thickness 3 mm | `cutout.stl` |

Run [measure.py](measure.py) as described in the [section guide](sections.md). We checked 24 probes per file and swept all 192 columns of row 48. The two sets share six locations.

## Measurements

| Mesh | Extents in mm | Triangles | Probe CSV | Gradient CSV |
| --- | --- | ---: | --- | --- |
| Lithophane | 96 × 48 × 3 | 38,006 | [24 probes](lithophane.csv) | [192 samples](lithophane-ramp.csv) |
| Relief | 96 × 47.7487 × 4.6 | 38,006 | [24 probes](relief.csv) | [192 samples](relief-ramp.csv) |
| Cutout | 96 × 48 × 3 | 41,220 | [24 probes](cutout.csv) | [192 samples](cutout-ramp.csv) |

The relief uses the ratio of sample intervals, 95/191. The lithophane keeps the original image ratio of 96/192. This explains the 0.2513 mm difference in height at a width of 96 mm.

| Source pixel | Lithophane mm | Relief mm | Cutout mm |
| --- | ---: | ---: | ---: |
| Black, opaque | 3.0000 | 1.6000 | 3 |
| Gray 128, opaque | 1.8957 | 3.1059 | 3 |
| White, opaque | 0.8000 | 4.6000 | 0 |
| Black, alpha 128 | 1.9043 | 3.0941 | 3 |
| Black, alpha 127 | 1.8957 | 3.1059 | 0 |
| Black, alpha 0 | 0.8000 | 4.6000 | 0 |

All 72 fixed probes agreed with the expected mappings within 0.001 mm. The full gradient exposed a difference the six center samples missed.

* **Lithophane.** All 192 ramp samples matched within 0.001 mm. The dark end was thicker, so the default orientation works for backlighting.
* **Relief.** At 25 of 192 positions, the absolute error exceeded 0.001 mm. The largest difference was 0.011765 mm, one gray step at this depth. This workflow re-encodes the photo as JPEG before sampling the relief. The exact positions can vary by browser.
* **Cutout.** The ramp kept 97 columns. Column 96 had gray 128 and measured 3 mm. Column 97 had gray 130 and was empty. In the alpha row, the change from 128 to 127 also switched the output from solid to empty.

For a backlit image, test the dark and light endpoints. For a raised plaque, check that highlights face the desired direction. For lettering or a stencil, inspect partially transparent edges and verify that all intended pieces remain connected.

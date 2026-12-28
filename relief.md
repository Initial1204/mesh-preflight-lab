# Which side of the relief should be high?

![Five grayscale bands](fixtures/steps.png)

The [input PNG](fixtures/steps.png) uses five flat bands. Use the **Free relief** option on the [photo conversion page](https://aistlgenerator.net/photo-to-stl) and set a 2 mm relief depth. The solid base is 1.6 mm. Compare the centers of the bands, away from any interpolated edges.

| Gray | Light raised (mm) | Dark raised (mm) |
|---:|---:|---:|
| 0 | 1.60 | 3.60 |
| 64 | 2.10 | 3.10 |
| 128 | 2.60 | 2.60 |
| 192 | 3.11 | 2.09 |
| 255 | 3.60 | 1.60 |

These are ideal heights rounded to 0.01 mm, using 1.6 + 2 × gray / 255 and the inverse. Both outputs have the same maximum height. To distinguish them, move a horizontal section just above 2.6 mm in a slicer. Look for the side with two surviving plateaus.

A relief encodes brightness. Specular highlights become peaks and shadows become grooves. For a logo, start with a clean grayscale mask to avoid turning a photographed shadow into a feature.

[Back to the lab](README.md)

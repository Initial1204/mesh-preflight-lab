# A grayscale and alpha test card for photo-to-STL tools

Created by AI STL Generator. The example converters below are our own. The PNG generator and measurement scripts use the Python 3 standard library.

![Gray swatches, a horizontal ramp, a black opacity scale and a black registration bar](gray-alpha.png)

Use [gray-alpha.png](gray-alpha.png) at its original size. A screenshot can flatten the alpha channel, and resizing can blur the two pixels on opposite sides of a cutoff. To regenerate the 192 × 96 RGBA file, run `python chart.py` from this directory.

## Read the card

Pixel coordinates start at (0, 0) in the upper left. All three color channels have the same byte value. For the six columns, sample X at 16, 48, 80, 112, 144 and 176.

| Rows | Probe Y | Pixels from left to right | What to check |
| --- | --- | --- | --- |
| 0–31 | 16 | Opaque gray values 0, 64, 128, 192, 240, 255 | Which end becomes thickest |
| 32–63 | 48 | Opaque ramp, nearest integer to 255 × X / 191 | Banding and the mask cutoff |
| 64–87 | 76 | Black with alpha 255, 192, 128, 127, 64, 0 | Compositing versus a hard alpha threshold |
| 88–95 | 92 | Opaque black across the full width | Orientation and scale |

The bottom bar keeps the full 192-pixel width in a dark-pixel cutout even when the right half of the chart disappears. The adjacent alpha values 128 and 127 make a useful boundary test. They look nearly identical but produce opposite decisions at an inclusive threshold of 128.

## Run a first check

1. Open [Lithophane Maker](https://aistlgenerator.net/lithophane-maker) and choose the original PNG.
2. Set width to 96 mm, thin to 0.8 mm and thick to 3 mm. Update the 3D model, then save the STL as `lithophane.stl`.
3. Run `python measure.py lithophane lithophane.stl`. It checks 24 positions against the image bytes.

For a gray byte G and alpha byte A over a white background, the expected darkness is `(1 − G/255) × A/255`. Multiply by 2.2 mm and add 0.8 mm. These are the expected thicknesses in millimeters.

| Probe | X 16 | X 48 | X 80 | X 112 | X 144 | X 176 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Gray steps | 3.000 | 2.448 | 1.896 | 1.344 | 0.929 | 0.800 |
| Alpha steps | 3.000 | 2.456 | 1.904 | 1.896 | 1.352 | 0.800 |

The bottom bar should be 3 mm throughout. If it appears at the top, check the Y direction of the image or the viewing angle. If the fully transparent patch is 3 mm thick, check whether the decoder discarded alpha and kept its black RGB values.

See the [binary STL section method](sections.md) for the geometry behind the check and the [three-export comparison](comparison.md) for measured results and downloadable CSVs.

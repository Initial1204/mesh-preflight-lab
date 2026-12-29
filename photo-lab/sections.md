# Measuring thickness on a binary STL section

By AI STL Generator. This procedure uses our [test card](gray-alpha.png) and the three presets in the [export comparison](comparison.md). It needs Python 3 and the two scripts in this folder.

## Obtain a line profile

For a reproducible example, use the **Free relief** mode in [Photo to STL](https://aistlgenerator.net/photo-to-stl#relief). Choose the original PNG, set width to 96 mm and depth to 3 mm, leave “Raise dark areas” unchecked and create the relief. Save the mesh as `relief.stl`. Measure it before any slicer rotation or scaling.

```sh
python measure.py relief relief.stl > probes.csv
python measure.py relief relief.stl --row 48 > ramp.csv
```

The first command checks six positions on each of four rows. The second covers every pixel on a horizontal section through the gradient. To reproduce the other profiles, use `lithophane` or `cutout` as the first argument and provide the matching STL.

## Map image coordinates to the mesh

The [reader](measure.py) checks the 80-byte header, reads the little-endian triangle count and requires a file size of `84 + 50 × count` bytes. Each triangle supplies three XYZ coordinates. The script derives the bounding box from those vertices, so translating the model does not change the measurement.

Let W and H be the measured width and height in XY. At source pixel (i, j), the two height fields use these sample positions.

```text
x = xmin + W × i / 191
y = ymax − H × j / 95
```

The cutout treats each pixel as an area. Probe the centers of the cells to avoid vertical walls.

```text
x = xmin + W × (i + 0.5) / 192
y = ymax − H × (j + 0.5) / 96
```

## Intersect one section

1. Retain triangles whose Y range contains the chosen Y coordinate.
2. For each X probe, solve `P = A + u(B − A) + v(C − A)` in XY. Skip vertical faces with zero projected area. Keep intersections inside the triangle, where u and v are nonnegative and their sum is at most one.
3. Apply the same weights to the three Z values. A shared triangle edge can return the same height twice. Merge hits within 0.00001 mm.
4. For two distinct hits, subtract the lower Z from the higher. No hits means an empty cell. A single hit or more than two levels raises an error because these presets produce one continuous slab wherever material exists.

At (97, 48) the ramp contains gray 130. A relief with a 1.6 mm base and 3 mm travel predicts `1.6 + 3 × 130/255 = 3.129412 mm`. Our [measured profile](relief-ramp.csv) gives 3.117647 mm, a difference of one gray step.

## Interpret the return code

CSV goes to standard output and the summary goes to standard error. The command returns 0 within tolerance, 1 on excessive thickness error and 2 on invalid input. The comparison allows 0.001 mm for lithophane and cutout files and 0.04 mm for reliefs to accommodate image re-encoding. These are software regression tolerances. Printer accuracy, light transmission and layer adhesion require physical tests.

The reader accepts up to 150,000 triangles in a binary STL. Its scale check assumes millimeters, a flat back parallel to XY and the three reference presets. A rotated mesh, stacked shells or arbitrary cavities require a different intersection strategy.

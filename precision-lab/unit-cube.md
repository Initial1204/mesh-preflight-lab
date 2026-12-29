# Recover the intended unit with a reference dimension

AI STL Generator · A geometry and unit exercise prepared with AI assistance.

An STL arrives without a drawing. A note says the longest edge measures 203.2 mm. The viewer shows 8. Is this a file made in inches, a scaled sample, or the wrong part? One measurement suggests the factor. A second measurement tests the hypothesis.

## Calculate before converting

Use [local.stl](local.stl), a twelve-triangle prism. For this exercise the designer intended inches. The coordinates span 0.25 × 8 × 4 units. Dividing the known length by 8 gives 25.4 mm per unit. Ask for the narrow dimension as a cross-check. An independent measurement of 6.35 mm would agree.

| Interpretation | X in mm | Y in mm | Z in mm | Solid volume in mm³ |
| --- | ---: | ---: | ---: | ---: |
| Millimeters | 0.25 | 8 | 4 | 8 |
| Inches | 6.35 | 203.2 | 101.6 | 131,096.512 |

The volume changes by 25.4³. Multiplying the volume by 25.4 only once would give 203.2 mm³, a plausible-looking number that has the wrong dimensions.

## Verify a 3MF export independently

Load the file in our [STL to 3MF converter](https://aistlgenerator.net/stl-to-3mf), select inches as the original unit and save the result as `part.3mf`. Use this Python check on the simple one-object export. It reads the unit declaration and bounds from the model XML. It assumes the build does not rescale or rotate the object.

```python
from zipfile import ZipFile
from xml.etree.ElementTree import fromstring

with ZipFile("part.3mf") as z:
    model = fromstring(z.read(next(n for n in z.namelist() if n.endswith(".model"))))
scale = {"millimeter": 1, "inch": 25.4}[model.get("unit", "millimeter")]
for axis in "xyz":
    values = [float(v.get(axis)) for v in model.findall(".//{*}vertex")]
    print(axis, round((max(values) - min(values))*scale, 3))
```

The expected lines end in 6.35, 203.2 and 101.6. Confirm these values in a slicer too. An exporter can store additional transforms in a build item or nested component. For an assembly, apply those transforms before checking overall size. Keep the source STL and a note of the reference dimensions alongside the verified package.

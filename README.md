# Mesh preflight lab

Five tiny files to answer a practical question before slicing: **did a conversion preserve the thing you care about?** A preview can hide missing faces, changes in scale and lost part transforms.

Try two interactive experiments in your browser. [Check the clearance of a scaled hole](https://initial1204.github.io/mesh-preflight-lab/) or [move a cutting plane through overlapping shells](https://initial1204.github.io/mesh-preflight-lab/section.html). Both run without uploading a file.

| Exercise | Input | Test oracle |
|---|---|---|
| [Open boundary](boundary.md) | [no-top.stl](fixtures/no-top.stl) | 10 faces, 4 boundary edges |
| [Width from height](scale.md) | [block.stl](fixtures/block.stl) | 30 × 12 × 20 mm |
| [Part selection](assembly.md) | [pair.3mf](fixtures/pair.3mf) | 2 parts, 44.45 mm combined X span |
| [Node transform](transform.md) | [stretch.glb](fixtures/stretch.glb) | World-space X:Y:Z = 30:20:12 |
| [Relief polarity](relief.md) | [steps.png](fixtures/steps.png) | Five tones from 0 through 255 |

Download the [repository archive](https://github.com/Initial1204/mesh-preflight-lab/archive/refs/heads/main.zip) and extract it. The files are ready to use. To reproduce them, run `python generate.py` with Python 3.9 or newer. Running it replaces the five fixtures. Run `python audit.py` to inspect the STL inputs, or pass a binary STL export as an argument to measure it separately.

The dimensions above are calculated from the input geometry. Each exercise includes a failure signature, an expected result and a browser workflow. Use any converter or slicer that supports the input. No account, AI generation or physical print is needed.

**Disclosure.** This project was prepared for [AI STL Generator](https://aistlgenerator.net/) using AI assistance. The links in the exercises open its free tools. These synthetic cases test specific behaviors. They do not establish an overall repair rate or guarantee a successful print.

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

## Bench tests

[Choose from 20 diagnostic cases](bench/README.md) with downloadable models, image targets and production worksheets. Try the four-fin 3MF to check instancing, or compare two spool weights before a long print.

## Additional experiments

For offline exercises, download the full archive above and open each lab's README.

| Lab | Reproducible result |
| --- | --- |
| [Binary precision](precision-lab/README.md) | Five tiny STL fixtures isolate rounding, split edges and extra sheets. Check the [edge counts](precision-lab/edge-incidence.md) or [read a 3MF unit](precision-lab/unit-cube.md). |
| [Photo test card](photo-lab/README.md) | A transparent PNG and 72 probes distinguish three image workflows. [Measure the surface](photo-lab/sections.md) or [compare the exports](photo-lab/comparison.md). |
| [FDM worksheet](cost-lab/README.md) | Check eleven synthetic cost scenarios. Separate [failed attempts](cost-lab/failure-model.md) from [rounding and allocation](cost-lab/rounding-and-allocation.md). |

Six more browser experiments run entirely on your device.

- [Rotate a part to fit the bed](https://initial1204.github.io/mesh-preflight-lab/orientation.html)
- [Check a thin wall after scaling](https://initial1204.github.io/mesh-preflight-lab/wall-width.html)
- [Reverse a triangle and watch the volume](https://initial1204.github.io/mesh-preflight-lab/signed-volume-winding.html)
- [Preview quantized thickness steps](https://initial1204.github.io/mesh-preflight-lab/lithophane-tone-steps.html)
- [Price the time lost to failures](https://initial1204.github.io/mesh-preflight-lab/failed-print-log.html)
- [Compare supports with batch savings](https://initial1204.github.io/mesh-preflight-lab/batch-support-break-even.html)

**Disclosure.** This project was prepared for [AI STL Generator](https://aistlgenerator.net/) using AI assistance. The links in the exercises open its free tools. These synthetic cases test specific behaviors. They do not establish an overall repair rate or guarantee a successful print.

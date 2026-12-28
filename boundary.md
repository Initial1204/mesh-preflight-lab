# Should that opening be filled?

Start with [no-top.stl](fixtures/no-top.stl). The block has a bottom and four sides. Each rectangle contributes two triangles. Four edges on the rim belong to one triangle each. The diagonal of every side belongs to two.

1. Run `python audit.py fixtures/no-top.stl`. Expect 10 triangles and four boundary edges.
2. Load the same file twice in the [browser mesh checker](https://aistlgenerator.net/stl-repair). Keep simple hole filling off for the first export. For the second, reload the original and turn it on.
3. Measure the two downloads with `python audit.py path/to/file.stl`. If the cap uses the two triangles of a normal rectangle, the second result has 12 triangles and zero open edges. A different triangulation can also close the loop.
4. Compare the top silhouette with [the closed control](fixtures/block.stl). The bounding box is unchanged in both cases, so a size check alone misses this edit.

**Why intent matters.** A cap restores a solid block. If the designer intended a tray, closing the mouth changes its function. The open surface also lacks wall thickness. Model an inner cavity and a solid rim for a printable tray.

[Back to the lab](README.md)

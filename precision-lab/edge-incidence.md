# Is the defect a slit or an extra sheet?

AI STL Generator · Mesh inspection exercise prepared with AI assistance.

A slicer paints an edge red. Before choosing a repair, determine whether the mesh lacks a neighbor or has too many. These small binary STL files keep the test local and let you compare the counts with a [short independent parser](precision.py).

## Make two controlled changes

1. Begin with [local.stl](local.stl). A box has twelve triangles and 36 directed half-edges. Pairing them gives 18 distinct undirected edges including the face diagonals.
2. In [slit.stl](slit.stl), move just one occurrence of the vertex (0, 8, 0) by 1/1024 mm along X. Its other occurrences remain fixed. The bounding box is unchanged. Two old edges lose a neighbor and two new edges have none. The triangle still has positive area.
3. In [flap.stl](flap.stl), attach a triangular sheet along the edge from (0, 0, 0) to (0, 0, 4). Its third vertex is (−1, 0, 2). Two new edges have a single neighbor. The shared vertical edge now has three incident triangles.

| File | Triangles | Distinct vertices | Edges used once | Edges used more than twice |
| --- | ---: | ---: | ---: | ---: |
| local | 12 | 8 | 0 | 0 |
| slit | 12 | 9 | 4 | 0 |
| flap | 13 | 9 | 2 | 1 |

## Reconcile the two counters

Run `python precision.py` in this folder to reproduce [the table](observed.csv). Then inspect each copy with our [STL Repair](https://aistlgenerator.net/stl-repair) tool. Keep hole filling disabled for the first pass. Record boundary and non-manifold edges separately. Exact comparison preserves the very small split. A tolerance-based weld could change the result.

For the slit, move the single shifted vertex back in the source mesh. For the extra sheet, decide whether it represents an intentional rib. If so, give it thickness and join it to the box. Capping its two outer edges alone would leave the third edge attached to too many faces.

**Control question.** If two copies of the same triangle are appended to the original box, which counts change? Before deduplication all three of that triangle’s edges have four uses. After removing the two copies all 18 edges are paired again. Compare numbers at the same stage of processing.

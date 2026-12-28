"""Exact-coordinate binary STL inspection. Run with zero or more paths."""
from collections import Counter
from pathlib import Path
from struct import unpack_from
import sys

def inspect(path):
    raw = path.read_bytes()
    if len(raw) < 84:
        raise ValueError("Missing binary STL header")
    count, = unpack_from('<I',raw,80)
    if not count or len(raw) != 84+50*count:
        raise ValueError("Expected a nonempty binary STL with no trailing data")
    edges = Counter()
    for i in range(count):
        a,b,c = [unpack_from('<3f',raw,96+50*i+12*j) for j in range(3)]
        edges.update(tuple(sorted(e)) for e in [(a,b),(b,c),(c,a)])
    spans = [max(axis)-min(axis) for axis in zip(*(point for e in edges for point in e))]
    return count, sum(n==1 for n in edges.values()), sum(n>2 for n in edges.values()), spans

if __name__ == '__main__':
    paths = list(map(Path,sys.argv[1:])) or sorted((Path(__file__).parent/'fixtures').glob('*.stl'))
    for path in paths:
        n,b,m,s = inspect(path)
        print(path.name, 'triangles', n, 'boundary', b, 'edges shared by >2 faces', m, 'XYZ spans', *[round(x,5) for x in s])
    print("Exact coordinates only. No test for self-intersections, winding or printability.")

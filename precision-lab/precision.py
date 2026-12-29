"""Binary STL examples for coordinate precision, topology and unit checks. No dependencies."""
import csv
import math
from collections import Counter
from pathlib import Path
from struct import pack, iter_unpack, unpack_from

here = Path(__file__).resolve().parent

def box(x):
    corners = [(x + dx, y, z) for z in (0, 4) for dx, y in
               ((0, 0), (0.25, 0), (0.25, 8), (0, 8))]
    for q in ((3,2,1,0), (4,5,6,7), (0,1,5,4), (1,2,6,5),
              (2,3,7,6), (3,0,4,7)):
        a,b,c,d = [corners[i] for i in q]
        yield a,b,c
        yield a,c,d

def encode(tris):
    out = bytearray(80) + pack('<I', len(tris))
    for a,b,c in tris:
        u,v = [[z-x for z,x in zip(p,a)] for p in (b,c)]
        k = [u[i-2]*v[i-1] - u[i-1]*v[i-2] for i in range(3)]
        n = [w / math.sqrt(sum(y*y for y in k)) for w in k]
        out.extend(pack('<12fH',*n,*a,*b,*c,0))
    return out

def audit(buf):
    assert len(buf) == 84 + 50 * unpack_from('<I',buf,80)[0]
    pts,edges,flat = set(),Counter(),0
    for rec in iter_unpack('<12fH',buf[84:]):
        tri = [rec[i:i+3] for i in (3,6,9)]
        pts.update(tri)
        if len(set(tri))<3:
            flat += 1
            continue
        for a,b in zip(tri,tri[1:]+tri[:1]):
            edges[tuple(sorted((a,b)))] += 1
    x,y,z = [[v[i] for v in pts] for i in range(3)]
    dims = [max(v)-min(v) for v in (x,y,z)]
    return [*dims,len(pts),flat,sum(c==1 for c in edges.values()),sum(c>2 for c in edges.values())]

def generate():
    data = {'local':list(box(0)), 'limit':list(box(2**21)), 'lost':list(box(2**22))}
    for name,dx in [('slit',1/1024)]:
        tris = list(box(0))
        a,b,c = tris[0]
        tris[0] = ((a[0]+dx,a[1],a[2]),b,c)
        data[name] = tris
    data['flap'] = list(box(0))+[((0,0,0),(0,0,4),(-1,0,2))]
    rows = []
    for name,tris in data.items():
        fn = here/(name+'.stl')
        fn.write_bytes(encode(tris))
        row = audit(fn.read_bytes())
        rows.append([name,*row])
    assert rows[0][1:]==rows[1][1:]==[0.25,8,4,8,0,0,0]
    assert rows[2][1:]==[0,8,4,4,8,0,0]
    assert rows[3][1:]==[0.25,8,4,9,0,4,0]
    assert rows[4][-2:]==[2,1]
    with open(here/'observed.csv','w',newline='',encoding='utf-8') as f:
        csv.writer(f).writerows([['id','X','Y','Z','vertices','collapsed','boundary','overused'],*rows])

if __name__=='__main__':
    generate()
    print((here/'observed.csv').read_text())

"""Generate five tiny fixtures using Python 3.9+ and no extra packages."""
import json
from pathlib import Path
from struct import pack
from zipfile import ZipFile, ZIP_DEFLATED
import zlib

out = Path(__file__).parent / 'fixtures'
out.mkdir(exist_ok=True)
# Bottom, top, then four side walls. Counterclockwise from outside.
faces = [(0,2,1),(0,3,2),(4,5,6),(4,6,7),(0,1,5),(0,5,4),
         (1,2,6),(1,6,5),(2,3,7),(2,7,6),(3,0,4),(3,4,7)]

def box(x,y,z):
    return [(0,0,0),(x,0,0),(x,y,0),(0,y,0),(0,0,z),(x,0,z),(x,y,z),(0,y,z)]

def stl(name, triangles):
    points = box(30,12,20)
    raw = pack('<80sI', b'Asymmetric block in mm', len(triangles))
    for i,j,k in triangles:
        a,b,c = points[i],points[j],points[k]
        u,v = [[p[q]-a[q] for q in range(3)] for p in (b,c)]
        n = [u[q-2]*v[q-1]-u[q-1]*v[q-2] for q in range(3)]
        length = sum(t*t for t in n)**0.5
        raw += pack('<12fH', *(t/length for t in n), *a,*b,*c,0)
    (out/name).write_bytes(raw)

def part(number, name, dims):
    verts = ''.join(f'<vertex x="{x}" y="{y}" z="{z}"/>' for x,y,z in box(*dims))
    tris = ''.join(f'<triangle v1="{i}" v2="{j}" v3="{k}"/>' for i,j,k in faces)
    return f'<object id="{number}" type="model" name="{name}"><mesh><vertices>{verts}</vertices><triangles>{tris}</triangles></mesh></object>'

def assembly():
    types = '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>'
    rels = '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>'
    model = ('<model unit="inch" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><resources>'
             +part(1,'Foot',(1,.5,.25))+part(2,'Post',(.25,.25,.75))+
             '</resources><build><item objectid="1"/><item objectid="2" transform="1 0 0 0 1 0 0 0 1 1.5 0 0"/></build></model>')
    with ZipFile(out/'pair.3mf','w',ZIP_DEFLATED) as archive:
        for name,xml in [('3D/3dmodel.model',model),('_rels/.rels',rels),('[Content_Types].xml',types)]:
            archive.writestr(name,'<?xml version="1.0" encoding="UTF-8"?>'+xml)

def glb():
    # glTF uses metres and Y-up. A non-uniform node scale doubles height.
    pts = box(.03,.01,.012)
    buf = b''.join(pack('<3f',*p) for p in pts)+b''.join(pack('<3H',*f) for f in faces)
    doc = dict(asset={'version':'2.0'},scene=0,scenes=[dict(nodes=[0])],
        nodes=[dict(mesh=0,scale=[1,2,1])],meshes=[dict(primitives=[dict(attributes=dict(POSITION=0),indices=1)])],
        buffers=[dict(byteLength=len(buf))],bufferViews=[dict(buffer=0,byteLength=96,target=34962),
        dict(buffer=0,byteOffset=96,byteLength=72,target=34963)],
        accessors=[dict(bufferView=0,componentType=5126,count=8,type='VEC3',min=[0,0,0],max=[.03,.01,.012]),
        dict(bufferView=1,componentType=5123,count=36,type='SCALAR')])
    encoded = json.dumps(doc).encode()
    encoded += b' '*(-len(encoded)%4)
    data = pack('<I4s',len(encoded),b'JSON')+encoded+pack('<I4s',len(buf),b'BIN\0')+buf
    (out/'stretch.glb').write_bytes(pack('<4sII',b'glTF',2,12+len(data))+data)

def steps():
    def chunk(tag,data):
        return pack('>I',len(data))+tag+data+pack('>I',zlib.crc32(tag+data))
    row = bytes([0])+bytes(v for v in (0,64,128,192,255) for _ in range(40))
    data = chunk(b'IHDR',pack('>2I5B',200,80,8,0,0,0,0))+chunk(b'IDAT',zlib.compress(row*80))
    (out/'steps.png').write_bytes(b'\x89PNG\r\n\x1a\n'+data+chunk(b'IEND',b''))

if __name__ == '__main__':
    stl('block.stl',faces)
    stl('no-top.stl',faces[:2]+faces[4:])
    assembly()
    glb()
    steps()

"""Run with Python 3.10+ and Pillow. All checks use local sample data."""
from collections import Counter
from pathlib import Path
from struct import unpack_from
from xml.etree import ElementTree as ET
from zipfile import ZipFile
import csv
import json
import math
import re

from PIL import Image, ImageChops

samples = Path(__file__).parent / 'samples'
passed = []


def check(name, actual, expected):
    if actual != expected:
        raise ValueError(f'{name}: {actual} != {expected}')
    passed.append(name)
    print(f'{name:14} {actual}')


def stl(name):
    data = (samples / (name + '.stl')).read_bytes()
    count, = unpack_from('<I', data, 80)
    if len(data) != 84 + 50 * count:
        raise ValueError(name)
    return [[unpack_from('<3f', data, 96 + 50*i + j*12) for j in range(3)]
            for i in range(count)]


def span(mesh):
    return [max(axis)-min(axis) for axis in zip(*(p for tri in mesh for p in tri))]


def cross(a, b):
    return [a[i-2]*b[i-1] - a[i-1]*b[i-2] for i in range(3)]


def subtract(a, b):
    return [x-y for x, y in zip(a, b)]


def measures(mesh):
    area = volume6 = 0
    for a, b, c in mesh:
        area += math.hypot(*cross(subtract(b, a), subtract(c, a))) / 2
        volume6 += sum(x*y for x, y in zip(a, cross(b, c)))
    return area, volume6 / 6


check('elbow', measures(stl('elbow')), (1368, 2304))
roof = stl('double-skin')
edges = Counter(tuple(sorted((tri[i-1], tri[i]))) for tri in roof for i in range(3))
clean = list(dict.fromkeys(map(tuple, roof)))
check('double-skin', (len(roof), len(clean), edges.most_common(1)[0][1],
                      measures(clean)[1]), (14, 12, 4, 1764))
check('taper', [x * 0.75 for x in span(stl('taper'))], [24, 18, 12])
check('imperial', [x * 25.4 for x in span(stl('imperial'))], [31.75, 15.875, 3.175])

with ZipFile(samples / 'comb.3mf') as archive:
    doc = ET.fromstring(archive.read('3D/3dmodel.model'))
places = [float(t.attrib['transform'].split()[9]) for t in doc.findall('.//{*}item')]
xs = [float(p.attrib['x']) for p in doc.findall('.//{*}vertex')]
check('comb', (places, max(places)+max(xs)-min(xs)), ([0, 11, 22, 33], 37))
buf = (samples / 'twins.glb').read_bytes()
scene = json.loads(buf[20:20+unpack_from('<I', buf, 12)[0]])
parent, left, right = scene['nodes']
factor = parent['scale'][0] * 1000
width = scene['accessors'][0]['max'][0] * factor
origin = right['translation'][0] * factor
check('twins', (width, origin-width, origin+width), (60, 20, 140))


def runs(values):
    return [len(s) for s in re.findall('1+', ''.join('1' if x else '0' for x in values))]


def image(filename):
    return Image.open(samples / filename)


a = image('vent.png').getchannel('A')
check('vent', (a.getbbox(), runs(a.getpixel((x, 30)) for x in range(a.width)),
               runs(a.getpixel((x, 100)) for x in range(a.width))),
      ((20, 20, 280, 180), [185, 65], [35, 50, 35]))
path = ET.parse(samples / 'stair.svg').find('.//{*}path').get('d')
x = y = area = 0
for cmd, value in re.findall(r'([HV])(\d+)', path):
    if cmd == 'H':
        x = int(value)
    else:
        area += x * (int(value)-y)
        y = int(value)
check('stair', area * 3, 4500)
a = image('equalizer.png').getchannel('A')
check('equalizer', runs(a.getpixel((x, 120)) for x in range(a.width)), [40]*5)
ink = image('ink.png')
check('ink', [runs(ink.getpixel((55, y)) < t for y in range(200)) for t in (128, 180)],
      [[3, 3], [3, 3, 3]])
diff = ImageChops.difference(image('bars.png'), image('bars.jpg'))
peak, count = diff.getextrema()[1], sum(diff.histogram()[10:])
# JPEG decoders can round the same pixels differently.
print('JPEG peak error and pixels changing by >=10', peak, count)
check('bars', peak > 65 and 2600 < count < 3600, True)
light = image('light.png')
check('light', [runs(light.getpixel((x, y)) == 255 for y in range(240))
                for x in range(50, 400, 100)], [[n]*10 for n in (2, 4, 8, 12)])
arrow = image('arrow.png')
check('arrow', (arrow.size, 5*45/60, 2*45/60), ((300, 180), 3.75, 1.5))
tone = image('ramp.png').getpixel((0, 90))
check('ramp', [round(2 + 4*(tone/255)**g, 3) for g in (1, 2)], [4.008, 3.008])
focus = image('focus.png')
check('focus', [n*72/focus.width for n in runs(focus.getpixel((x, 90)) < 128
                                              for x in range(focus.width))],
      [0.4, 0.8, 1.6, 3.2, 6.4])


def rows(name, calculate, expected):
    with (samples / (name+'.csv')).open() as stream:
        table = csv.reader(stream)
        next(table)
        check(name, [round(calculate(*map(float, r)), 5) for r in table], expected)


rows('queue', lambda est, actual, job, n, heat, swap:
     n*(job*actual/est+heat)+(n-1)*swap, [603, 450])
rows('reels', lambda length, d, density, gross, core, reserve:
     math.floor((gross-core-reserve)/(length*math.pi*(d/2)**2*density)), [2, 1])
rows('power', lambda heat, minutes, run, h, idle, wait, rate, n:
     (heat*minutes/60+run*h+idle*wait/60)*rate*n/1000, [2.46, 2.13])
rows('labor', lambda g, kg, extra, n, h, w, rate, minutes, wage, wear:
     g*kg*(1+extra/100)/1000+h*(wear+w*rate/1000)+minutes*wage/60, [7.06, 5.18])
rows('bundle', lambda unit, packing, n, fixed, fee, margin:
     math.ceil((unit*n+packing+fixed)*10000/(100-fee-margin))/100, [7.20, 30.54])
print(f'{len(passed)} samples checked')

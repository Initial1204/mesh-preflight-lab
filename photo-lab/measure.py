"""Measure Z thickness on sections of the three gray-alpha.png binary STL exports."""

import argparse
import csv
import math
from pathlib import Path
import struct
import sys

from chart import WIDTH, HEIGHT, pixel


RECORD = struct.Struct("<12fH")
MODES = ("lithophane", "relief", "cutout")


def load(path):
    size = path.stat().st_size
    with path.open("rb") as file:
        header = file.read(84)
        if len(header) != 84:
            raise ValueError("An 84-byte binary STL header is required.")
        count = struct.unpack_from("<I", header, 80)[0]
        if not 1 <= count <= 150000 or size != 84 + count * RECORD.size:
            raise ValueError("Expected a binary STL with 1 to 150,000 complete triangles.")
        faces = []
        lo, hi = [math.inf] * 3, [-math.inf] * 3
        for _ in range(count):
            face = RECORD.unpack(file.read(RECORD.size))[3:12]
            if not all(map(math.isfinite, face)):
                raise ValueError("One or more vertices have invalid coordinates.")
            for i in range(3):
                lo[i] = min(lo[i], *face[i::3])
                hi[i] = max(hi[i], *face[i::3])
            faces.append(face)
    return faces, lo, hi


def section(faces, y):
    """Keep only triangles crossing this horizontal image row in the XY plane."""
    return [f for f in faces if min(f[1::3]) <= y <= max(f[1::3])]


def thickness(strip, x, y):
    """Intersect a Z line with the section, merging hits on shared edges."""
    hits = []
    for ax, ay, az, bx, by, bz, cx, cy, cz in strip:
        det = (bx - ax) * (cy - ay) - (cx - ax) * (by - ay)
        if abs(det) < 1e-12:
            continue  # Vertical walls project to a line.
        u = ((x - ax) * (cy - ay) - (cx - ax) * (y - ay)) / det
        v = ((bx - ax) * (y - ay) - (x - ax) * (by - ay)) / det
        if min(u, v, 1 - u - v) >= -1e-9:
            hits.append(az + u * (bz - az) + v * (cz - az))
    levels = []
    for z in sorted(hits):
        if not levels or z - levels[-1] > 1e-5:
            levels.append(z)
    if not levels:
        return 0.0
    if len(levels) != 2:
        raise ValueError(f"Expected a single slab at ({x:.3f}, {y:.3f}), got {levels}")
    return levels[1] - levels[0]


def expected(mode, gray, alpha):
    if mode == "cutout":
        return 3.0 if alpha >= 128 and gray <= 128 else 0.0
    dark = (1 - gray / 255) * alpha / 255
    if mode == "lithophane":
        return 0.8 + 2.2 * dark
    return 1.6 + 3.0 * (1 - dark)


def measure(path, mode, row=None):
    faces, lo, hi = load(path)
    dims = [b - a for a, b in zip(lo, hi)]
    print(mode, len(faces), "triangles,", " x ".join(f"{v:.4f}" for v in dims), "mm", file=sys.stderr)
    target = (96, 96 * 95 / 191 if mode == "relief" else 48, 4.6 if mode == "relief" else 3)
    if any(abs(a - b) > 0.001 for a, b in zip(dims, target)):
        raise ValueError("Check the preset, orientation and scale. Expected dimensions in mm " + str(target))

    # Cutout pixels are cells. The two other meshes sample vertices at the pixel locations.
    offset = 0.5 if mode == "cutout" else 0
    rows = [row] if row is not None else [16, 48, 76, 92]
    columns = range(WIDTH) if row is not None else range(16, WIDTH, 32)
    for py in rows:
        y = hi[1] - dims[1] * (py + offset) / (HEIGHT - 1 + 2 * offset)
        strip = section(faces, y)
        for px in columns:
            x = lo[0] + dims[0] * (px + offset) / (WIDTH - 1 + 2 * offset)
            gray, alpha = pixel(px, py)
            predicted = expected(mode, gray, alpha)
            measured = thickness(strip, x, y)
            yield (mode, px, py, gray, alpha, x, y, predicted, measured, measured - predicted)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=MODES)
    parser.add_argument("file", type=Path)
    parser.add_argument("--row", type=int, help="Measure all 192 pixels of row 0 through 95")
    args = parser.parse_args()
    if args.row is not None and not 0 <= args.row < HEIGHT:
        parser.error("Row must be between 0 and 95.")
    try:
        samples = list(measure(args.file, args.mode, args.row))
    except (OSError, ValueError, struct.error) as error:
        parser.error(str(error))
    output = csv.writer(sys.stdout, lineterminator="\n")
    output.writerow(("mode", "px", "py", "gray", "alpha", "x_mm", "y_mm",
                     "expected_mm", "measured_mm", "error_mm"))
    for sample in samples:
        output.writerow([*sample[:5], *(f"{v:.6f}" for v in sample[5:])])
    tolerance = 0.04 if args.mode == "relief" else 0.001
    peak = max(abs(s[-1]) for s in samples)
    print(f"{len(samples)} samples. Maximum absolute error {peak:.6f} mm.", file=sys.stderr)
    return int(peak > tolerance)


if __name__ == "__main__":
    sys.exit(main())

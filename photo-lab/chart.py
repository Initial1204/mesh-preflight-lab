"""Generate a grayscale and alpha calibration chart with Python 3 alone."""

from pathlib import Path
from struct import pack
from zlib import compress, crc32


WIDTH, HEIGHT = 192, 96
GRAY = (0, 64, 128, 192, 240, 255)
ALPHA = (255, 192, 128, 127, 64, 0)


def pixel(x, y):
    """Return the grayscale channel and alpha byte for a top-left PNG coordinate."""
    if y < 32:
        return GRAY[x // 32], 255
    if y < 64:
        return (255 * x + 95) // 191, 255
    if y < 88:
        return 0, ALPHA[x // 32]
    return 0, 255


def chunk(tag, data):
    return pack(">I", len(data)) + tag + data + pack(">I", crc32(tag + data))


def chart():
    rows = bytearray()
    for y in range(HEIGHT):
        rows.append(0)  # PNG filter type 0
        for x in range(WIDTH):
            gray, alpha = pixel(x, y)
            rows.extend((gray, gray, gray, alpha))
    header = pack(">IIBBBBB", WIDTH, HEIGHT, 8, 6, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header)
            + chunk(b"IDAT", compress(rows, 9)) + chunk(b"IEND", b""))


if __name__ == "__main__":
    target = Path(__file__).with_name("gray-alpha.png")
    target.write_bytes(chart())
    print(target.name, WIDTH, "x", HEIGHT, "RGBA")

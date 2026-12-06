"""Saturday 5 December 2026 — illustrated front page.

One image carrying 34 dated stories from Saturday 5 December 2026:
Ukraine toll 12+ with the Kaniv dam targeted, the Reko Diq siege
ending with 8 hostages dead, the first Fort Hood execution since
1961, 12 Gaza camps flooded, 30+ killed in Nigeria's Plateau,
Tianwen-2 asteroid sample at 03:59 UTC, Gambia counting marbles,
a missile over Riyadh intercepted, MI6 at 600,000+, Bitcoin at
$40,833, Chelsea 3-0 Liverpool, and Hadjar's maiden pole.

Running this program validates the bundled entry.png and writes it
to the output directory so the platform can pick it up unchanged.
"""

import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
MAX_EDGE = 1024


def load_entry(path):
    """Read the bundled image and check the basics before delivery."""
    if not os.path.isfile(path):
        raise FileNotFoundError(f"entry image missing: {path}")
    size = os.path.getsize(path)
    if size == 0:
        raise ValueError("entry image is empty")
    if size > MAX_BYTES:
        raise ValueError(f"entry image too large: {size} bytes")
    with open(path, "rb") as handle:
        head = handle.read(32)
    if not head.startswith(PNG_SIGNATURE):
        raise ValueError("entry image is not a PNG file")
    width, height = read_ihdr_dimensions(head)
    if width > MAX_EDGE or height > MAX_EDGE:
        raise ValueError(f"entry image too big: {width}x{height}")
    return size


def read_ihdr_dimensions(head):
    """Parse width and height from the PNG IHDR chunk.

    The first chunk after the 8-byte signature must be IHDR: a
    4-byte length, the type tag b'IHDR', then width and height as
    big-endian 32-bit integers.
    """
    if len(head) < 24:
        raise ValueError("entry image header is truncated")
    chunk_type = head[12:16]
    if chunk_type != b"IHDR":
        raise ValueError(f"first PNG chunk is {chunk_type!r}, not IHDR")
    width, height = struct.unpack(">II", head[16:24])
    if width == 0 or height == 0:
        raise ValueError(f"invalid PNG dimensions: {width}x{height}")
    return width, height


def deliver(source, dest_dir):
    """Copy the validated image into the output directory."""
    os.makedirs(dest_dir, exist_ok=True)
    target = os.path.join(dest_dir, "entry.png")
    shutil.copyfile(source, target)
    return target


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    dest_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        size = load_entry(source)
        target = deliver(source, dest_dir)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print("news-image-20261205 v4 front page delivered")
    print(f"source: {source} ({size} bytes)")
    print(f"output: {target}")
    print("stories: 34 dated items, Saturday 5 December 2026")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

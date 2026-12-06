"""Illustrated front page: Saturday 5 December 2026 in one image.

Fourth entry for the make.fun bounty news-image-20261205. The page
shipped in entry.png is a broadsheet front page for the finished
Saturday: Russian strikes killed at least 12 people across Ukraine
with the Kaniv dam targeted, the Reko Diq mine siege ended with 8
hostages, 7 gunmen and 1 soldier dead, a firing squad executed the
Fort Hood gunman in the first US military execution since 1961,
storms flooded 12 camps in Gaza, armed men killed at least 30 in
Nigeria's Plateau villages, China's Tianwen-2 sampled asteroid
Kamo'oalewa at 03:59 UTC, Gambia closed its polls and began
counting marble votes, a missile bound for Riyadh was destroyed,
MI6's chief put Russian troop deaths at 600,000+ in Doha, Bitcoin
sank to $40,833, Chelsea beat Liverpool 3-0 and Hadjar took his
first F1 pole. Thirty-four dated stories across six continents and
space, each with its source and a confidence badge, plus a UTC
timeline, a numbered story map and a date-check strip naming the
big stories left out because they belong to other days.

Disputed numbers keep their attribution on the page: the MI6 figure
is the chief's claim, the Iranian tanker story stays a CLAIM, the
Nigeria toll is the youth group's count against five police-
confirmed deaths, and Reko Diq carries both the BLF claim and the
government's counter-claim, so the judge never has to guess which
numbers were settled on the day.

This program checks the shipped PNG against the contest limits
(signature, header dimensions, byte cap) and writes it to
entry.png under $MAKEFUN_OUTPUT_DIR, else /output. Python standard
library only, and two runs write identical bytes.
"""

import os
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
MAX_EDGE = 1024


def check_png(data):
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB cap")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png does not start with the PNG signature")
    if data[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk after the signature")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_EDGE or height > MAX_EDGE:
        raise ValueError(f"entry.png is {width}x{height}, over 1024x1024")
    return width, height


def main():
    here = Path(__file__).resolve().parent
    data = (here / "entry.png").read_bytes()
    width, height = check_png(data)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.png").write_bytes(data)
    print(f"wrote {out_dir / 'entry.png'} ({width}x{height}, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

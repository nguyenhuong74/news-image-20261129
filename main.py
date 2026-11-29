#!/usr/bin/env python3
"""Ship the front page for Sunday 29 November 2026.

Reads assets/entry.png from this repository, verifies it is a complete,
well-formed PNG of 1024x1024 pixels and under 1 MiB (PNG signature,
every chunk's CRC, IHDR dimensions, image data present, IEND present
with nothing after it), then copies it byte-for-byte to
$MAKEFUN_OUTPUT_DIR/entry.png and checks the copy with sha256.

Standard library only. No network, no randomness.
"""

import hashlib
import os
import shutil
import struct
import sys
import zlib

LIMIT = 1_048_576
SIZE_W, SIZE_H = 1024, 1024
MAGIC = b"\x89PNG\r\n\x1a\n"


def die(message):
    print("main.py: error:", message, file=sys.stderr)
    sys.exit(1)


def validate(path):
    """Check path is a whole valid 1024x1024 PNG under 1 MiB."""
    try:
        with open(path, "rb") as handle:
            blob = handle.read()
    except OSError as exc:
        die("cannot read %s: %s" % (path, exc))
    if len(blob) > LIMIT:
        die("%s is %d bytes, over the 1 MiB limit" % (path, len(blob)))
    if len(blob) < 8 or blob[:8] != MAGIC:
        die("%s does not start with the PNG signature" % path)

    offset = 8
    width = height = None
    got_iend = False
    idat_total = 0
    while offset + 8 <= len(blob):
        size = struct.unpack(">I", blob[offset:offset + 4])[0]
        kind = blob[offset + 4:offset + 8]
        stop = offset + 12 + size
        if stop > len(blob):
            die("chunk %r at %d is truncated" % (kind, offset))
        body = blob[offset + 4:stop - 4]
        want_crc = struct.unpack(">I", blob[stop - 4:stop])[0]
        real_crc = zlib.crc32(body) & 0xFFFFFFFF
        if want_crc != real_crc:
            die("chunk %r at %d has a bad CRC" % (kind, offset))
        if kind == b"IHDR":
            if size != 13:
                die("IHDR has the wrong length")
            width, height = struct.unpack(">II", blob[offset + 8:offset + 16])
            if (width, height) != (SIZE_W, SIZE_H):
                die("image is %dx%d, expected %dx%d"
                    % (width, height, SIZE_W, SIZE_H))
        elif kind == b"IDAT":
            idat_total += size
        elif kind == b"IEND":
            got_iend = True
            if stop != len(blob):
                die("trailing bytes after IEND")
            break
        offset = stop
    if width is None:
        die("no IHDR chunk found")
    if not got_iend:
        die("no IEND chunk found")
    if idat_total == 0:
        die("no IDAT image data found")
    return width, height


def sha256_of(path):
    with open(path, "rb") as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(base, "assets", "entry.png")
    dest_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not dest_dir:
        die("MAKEFUN_OUTPUT_DIR is not set")
    width, height = validate(src)
    dest = os.path.join(dest_dir, "entry.png")
    os.makedirs(dest_dir, exist_ok=True)
    shutil.copyfile(src, dest)
    before = sha256_of(src)
    after = sha256_of(dest)
    if before != after:
        die("copy mismatch: %s != %s" % (after, before))
    print("main.py: wrote %s (%dx%d, sha256 %s)"
          % (dest, width, height, before))


if __name__ == "__main__":
    main()

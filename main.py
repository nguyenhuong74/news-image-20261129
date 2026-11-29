#!/usr/bin/env python3
"""Copy the committed news image to the grader output directory.

Standard library only. The picture itself lives in assets/entry.png;
this program just reproduces it byte for byte at the requested
destination and checks that what landed there is a valid PNG.
"""

import hashlib
import os
import shutil
import struct
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
SIZE_LIMIT = 1048576


def die(message):
    print("error: " + message, file=sys.stderr)
    return 1


def main():
    base = os.environ.get("MAKEFUN_BOT_DIR")
    if base:
        base = os.path.abspath(base)
    else:
        base = os.path.dirname(os.path.abspath(__file__))

    source = os.path.join(base, "assets", "entry.png")

    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if wanted:
        os.makedirs(wanted, exist_ok=True)
        target = os.path.join(wanted, "entry.png")
    else:
        target = source

    same = False
    try:
        same = os.path.samefile(source, target)
    except OSError:
        same = os.path.abspath(source) == os.path.abspath(target)

    if not same:
        shutil.copyfile(source, target)

    with open(target, "rb") as handle:
        blob = handle.read()

    if len(blob) >= SIZE_LIMIT:
        return die("output is %d bytes, over the 1 MiB limit" % len(blob))
    if len(blob) < 24 or not blob.startswith(PNG_MAGIC):
        return die("output does not start with the PNG magic bytes")
    if blob[12:16] != b"IHDR":
        return die("output has no IHDR chunk where one is expected")

    width, height = struct.unpack(">II", blob[16:24])
    digest = hashlib.sha256(blob).hexdigest()
    print("entry.png: %dx%d, %d bytes, sha256 %s" % (width, height, len(blob), digest))
    print("OK: entry.png copied and validated")
    return 0


if __name__ == "__main__":
    sys.exit(main())

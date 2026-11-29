"""Regenerate and check the front-page image for 29 November 2026.

This file uses only the Python standard library. It does not draw
anything itself: it runs tools/render.py, then inspects the PNG it
produced by reading the file header directly.

Run it from anywhere:

    python3 main.py

It prints the image path, its dimensions, its byte size and its
SHA-256, and it exits with a non-zero status if anything is wrong.
"""

import hashlib
import os
import struct
import subprocess
import sys
from pathlib import Path

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_dimensions(path):
    """Read width and height from a PNG's IHDR chunk, no imaging lib."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != PNG_SIGNATURE:
        raise ValueError(f"{path} is not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError(f"{path} has no IHDR chunk where expected")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    root = Path(__file__).resolve().parent
    renderer = root / "tools" / "render.py"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    output = (Path(output_dir) / "entry.png" if output_dir
              else root / "assets" / "entry.png")

    if not renderer.is_file():
        print(f"missing renderer: {renderer}", file=sys.stderr)
        return 1

    result = subprocess.run(
        [sys.executable, str(renderer), "--output", str(output)],
        check=False,
    )
    if result.returncode != 0:
        print(f"render failed with exit code {result.returncode}",
              file=sys.stderr)
        return result.returncode

    if not output.is_file():
        print(f"render produced no file: {output}", file=sys.stderr)
        return 1

    size = os.path.getsize(output)
    width, height = png_dimensions(output)
    digest = sha256_of(output)

    print(f"image: {output}")
    print(f"dimensions: {width}x{height}")
    print(f"size: {size} bytes")
    print(f"sha256: {digest}")

    problems = []
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        problems.append(
            f"expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}, "
            f"got {width}x{height}")
    if size >= MAX_BYTES:
        problems.append(f"expected under {MAX_BYTES} bytes, got {size}")

    if problems:
        for problem in problems:
            print(f"FAIL: {problem}", file=sys.stderr)
        return 1

    print("OK: image is 1024x1024 and under 1 MiB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

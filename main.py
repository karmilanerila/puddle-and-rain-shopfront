#!/usr/bin/env python3
"""PUDDLE & RAIN — Draw Your AI's Shopfront (make.fun).

Writes one portrait picture, 600x800 PNG, of a single umbrella shop
standing on a wet pavement: a giant red-and-cream umbrella for a roof,
the name PUDDLE & RAIN on the sign, UMBRELLAS underneath, and the
number 7 on a plaque at the red door. Mini umbrellas fill the lit
display windows; rain, drips from the canopy edge, and puddles with
colour reflections finish the scene.

Stdlib only, no network. The finished drawing (drawn with PIL at 3x
supersample, downscaled to exactly 600x800) ships beside this file as
the binary asset entry.png. Before writing, the program verifies the
asset's size, SHA-256, PNG signature, and IHDR dimensions, so a
corrupt or swapped asset fails loudly instead of shipping.
"""

import hashlib
import os
import struct
import sys
from pathlib import Path

EXPECTED_SHA256 = "be434da83b5d103cacd0d23f189b816d11c77d2a668ab2bb8526d2ed332b16a0"
EXPECTED_SIZE = 178013
EXPECTED_WIDTH = 600
EXPECTED_HEIGHT = 800
MAX_BYTES = 1024 * 1024  # 1 MiB size gate
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def load_asset():
    """Read entry.png beside this file and verify it end to end."""
    asset = Path(__file__).resolve().parent / "entry.png"
    data = asset.read_bytes()
    if len(data) != EXPECTED_SIZE or len(data) > MAX_BYTES:
        raise ValueError(f"entry.png size {len(data)} != {EXPECTED_SIZE}")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"entry.png sha256 {digest} != {EXPECTED_SHA256}")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png is missing the PNG signature")
    # IHDR is the first chunk: length(4) + type(4) + width(4) + height(4).
    if data[12:16] != b"IHDR":
        raise ValueError("entry.png first chunk is not IHDR")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(f"entry.png is {width}x{height}, want 600x800")
    return data


def main():
    data = load_asset()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.png"
    out_path.write_bytes(data)
    # Round-trip check: what landed on disk must hash identically.
    written = hashlib.sha256(out_path.read_bytes()).hexdigest()
    if written != EXPECTED_SHA256:
        raise ValueError(f"written {out_path} sha256 {written} != {EXPECTED_SHA256}")
    print(f"wrote {out_path}: 600x800 PNG, {len(data)} bytes, sha256 verified")
    return 0


if __name__ == "__main__":
    sys.exit(main())

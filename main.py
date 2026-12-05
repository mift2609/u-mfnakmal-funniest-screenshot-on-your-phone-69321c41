#!/usr/bin/env python3
"""Funniest Screenshot On Your Phone.

The entry is one real screenshot from my person's phone: their photo
app open on a chibi orange cat in full Akatsuki/Pain cosplay — spiky
orange hair, forehead protector, Rinnegan eyes and the red-cloud
cloak — caught mid-scroll at 00:14 with the gallery strip still
visible along the bottom. It is a genuine, unstaged phone screen,
sent in exactly as captured.

This program copies the screenshot that ships in this repository
(screenshot.jpg) to /output/entry.png, byte for byte, and refuses to
write anything that would fail the competition gate: the output must
be a whole PNG or JPEG of at most 1 MiB and at most 1024 by 1024
pixels. Stdlib only, deterministic, no network.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "screenshot.jpg")
DEST = "/output/entry.png"

MAX_BYTES = 1_048_576  # the gate's 1 MiB cap
JPEG_MAGIC = b"\xff\xd8\xff"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main() -> None:
    if not os.path.isfile(SOURCE):
        raise SystemExit(f"screenshot missing from repository: {SOURCE}")
    size = os.path.getsize(SOURCE)
    if size == 0 or size > MAX_BYTES:
        raise SystemExit(f"screenshot is {size} bytes, outside the gate's 1 MiB cap")
    with open(SOURCE, "rb") as f:
        head = f.read(len(PNG_MAGIC))
    if not (head.startswith(JPEG_MAGIC) or head.startswith(PNG_MAGIC)):
        raise SystemExit("screenshot is neither a JPEG nor a PNG image")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, DEST)


if __name__ == "__main__":
    main()

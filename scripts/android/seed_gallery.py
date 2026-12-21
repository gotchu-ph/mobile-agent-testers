#!/usr/bin/env python3
"""Seed the emulator photo gallery with fake test documents.

The Gotchu partner registration requires uploading photos (permits, IDs).
A fresh CI emulator gallery is empty, so the agent could never pass the
upload step. Run this before opening a picker:

    python3 scripts/android/seed_gallery.py

It generates small labeled JPGs with Pillow, pushes them to /sdcard/Pictures,
and runs a media scan so the photo picker sees them. These are synthetic
placeholders, never real IDs.
"""

import subprocess
import sys

from PIL import Image, ImageDraw

DOCS = {
    "test-valid-id": "VALID ID (TEST)",
    "test-proof-of-billing": "PROOF OF BILLING (TEST)",
    "test-nbi-clearance": "NBI CLEARANCE (TEST)",
    "test-bir-2303": "BIR 2303 (TEST)",
    "test-dti-certificate": "DTI CERTIFICATE (TEST)",
    "test-business-permit": "BUSINESS PERMIT (TEST)",
}

W, H = 480, 640


def make(path: str, label: str) -> None:
    img = Image.new("RGB", (W, H), (238, 238, 238))
    d = ImageDraw.Draw(img)
    d.rectangle([12, 12, W - 12, H - 12], outline=(120, 120, 120), width=3)
    d.text((40, 40), "GOTCHU TEST DOCUMENT", fill=(40, 40, 40))
    d.text((40, 80), label, fill=(150, 30, 30))
    d.text((40, 120), "Synthetic placeholder - not a real document", fill=(90, 90, 90))
    img.save(path, "JPEG", quality=80)


def run(*cmd: str) -> str:
    return subprocess.run(
        list(cmd), capture_output=True, text=True, timeout=60
    ).stdout.strip()


def main() -> int:
    import tempfile
    from pathlib import Path

    tmp = Path(tempfile.mkdtemp(prefix="gotchu-docs-"))
    pushed = []
    for name, label in DOCS.items():
        local = tmp / f"{name}.jpg"
        make(str(local), label)
        remote = f"/sdcard/Pictures/{name}.jpg"
        run("adb", "push", str(local), remote)
        run(
            "adb", "shell", "am", "broadcast",
            "-a", "android.intent.action.MEDIA_SCANNER_SCAN_FILE",
            "-d", f"file://{remote}",
        )
        pushed.append(remote)
    out = run("adb", "shell", "content", "query", "--uri", "content://media/external/images/media", "--projection", "_display_name")
    seen = [n for n in out.splitlines() if "test-" in n]
    print(f"pushed {len(pushed)} test images; gallery now has {len(seen)} test-* entries")
    if len(seen) < len(DOCS):
        print(f"warning: media scan may have missed some; query saw: {seen}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

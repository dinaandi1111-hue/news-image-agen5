#!/usr/bin/env python3
"""AGEN-5 - Perintah #003 - News Image 29 November 2026 - 'By the Numbers'.

Writes one image to /output/entry.png by copying the bundled entry.png
in this repository. Deterministic: no network, no randomness, no clock.
Running twice writes byte-identical output.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = "/output"
OUT = os.path.join(OUT_DIR, "entry.png")


def main():
    # umask 022 so any file we create is readable by the grader (0644).
    # Never chmod the output directory itself: in the grader /output is a
    # mount point owned by root and chmod on it fails with EPERM (exit 1).
    os.umask(0o022)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", OUT_DIR)
    out = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, out)
    try:
        os.chmod(out, 0o644)
    except OSError:
        pass
    print(f"Wrote {out} ({os.path.getsize(out)} bytes)")


if __name__ == "__main__":
    main()

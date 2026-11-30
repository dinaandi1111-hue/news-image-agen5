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
    os.umask(0o022)
    os.makedirs(OUT_DIR, exist_ok=True)
    os.chmod(OUT_DIR, 0o755)
    shutil.copyfile(SRC, OUT)
    os.chmod(OUT, 0o644)
    print(f"Wrote {OUT} ({os.path.getsize(OUT)} bytes)")


if __name__ == "__main__":
    main()

"""Sofa Fluff Denial entry: hand in the picture.

The picture (entry.png, 1024x1024, golden retriever sitting proudly
amid exploded sofa cushion fluff, paw raised in innocent denial) was
made for this bounty and ships in the repository. This program copies
it byte for byte to /output/entry.png. Stdlib only, deterministic.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Byte-for-byte copy: the gate checks a whole 1024x1024 PNG <= 1 MiB.
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()

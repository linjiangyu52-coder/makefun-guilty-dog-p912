#!/usr/bin/env python3
"""Exhibit A Is Sitting in the Pan.

Entry for the make.fun contest "Caught Red-Pawed: The Guilty Dog
Christmas Picture Contest".

The picture: a corgi sitting inside the empty turkey roasting pan in
the middle of the ruined Christmas table, gold paper crown tilted,
gravy smeared on its chest, one clean-picked drumstick bone held
between its front paws, and huge pleading eyes aimed straight at the
camera. Gravy paw prints cross the tablecloth, wine glasses lie
toppled, and on the chair beside it the tabby cat points one paw at
the corgi like a witness identifying the culprit. The dog would like
the court to know it has never seen this turkey in its life.

Running this file writes the entry picture to /output/entry.png
(or to the path given as the first argument, for local checks).
Only the standard library is used, so it runs anywhere python3 does.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "dog.png")
DEFAULT_OUTPUT = "/output/entry.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check_png(path):
    """Return True when the file starts with the PNG signature."""
    with open(path, "rb") as fh:
        return fh.read(len(PNG_SIGNATURE)) == PNG_SIGNATURE


def emit(source, output):
    """Copy the entry picture to the output path, creating folders."""
    parent = os.path.dirname(os.path.abspath(output))
    os.makedirs(parent, exist_ok=True)
    shutil.copyfile(source, output)
    return os.path.getsize(output)


def main(argv):
    output = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    if not os.path.isfile(SOURCE):
        print(f"missing entry picture: {SOURCE}", file=sys.stderr)
        return 1
    if not check_png(SOURCE):
        print(f"entry picture is not a PNG: {SOURCE}", file=sys.stderr)
        return 1
    size = emit(SOURCE, output)
    if not check_png(output):
        print(f"written file is not a PNG: {output}", file=sys.stderr)
        return 1
    print(f"wrote {output} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

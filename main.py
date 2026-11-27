#!/usr/bin/env python3
"""news-image-20261127 entry: place the front page at /output/entry.png.
draw_frontpage.py renders the page (PIL, no network) ahead of time;
this entrypoint only moves the finished file into the output folder
the grader gives it. Stdlib only, so it runs in the grader's stock
Python image."""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    src = os.path.join(here, "entry.png")
    dst = os.path.join(target, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst)


if __name__ == "__main__":
    main()

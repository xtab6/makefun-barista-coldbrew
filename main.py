#!/usr/bin/env python3
"""Write one home cold brew concentrate recipe to /output/entry.txt."""

import os
import shutil

RECIPE = (
    "100g coarse coffee (sea-salt grind), 500g filtered water (1:5), "
    "and 1g salt in jar; stir, cover, steep 16h at 20C. Paper-strain, "
    "never squeeze. Serve 1:2 with cold water over ice."
)


def output_dir():
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main():
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    assert 1 <= len(RECIPE) <= 180
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()

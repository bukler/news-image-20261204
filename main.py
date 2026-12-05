#!/usr/bin/env python3
"""Entry point for the make.fun "Sum up 4 December's world news in one
image" bounty (make.fun/bounty/news-image-20261204).

Copies the picture this repository ships, entry.png (1024 by 1024
pixels), to /output/entry.png. Standard library only, no network.
Run it twice and both runs write the same bytes.
"""
import pathlib

SOURCE = pathlib.Path(__file__).resolve().parent / "entry.png"
TARGET = pathlib.Path("/output/entry.png")


def run():
    blob = SOURCE.read_bytes()
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_bytes(blob)


if __name__ == "__main__":
    run()

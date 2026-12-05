# main.py — Python 3.13, no network, deterministic.
# Entry for the make.fun bounty "Sum up 4 December's world news in
# one image" (make.fun/bounty/news-image-20261204).
# The finished image is held in this repository as entry.png
# (1024x1024, <=1 MiB); this program copies it byte-for-byte to
# /output/entry.png. Running it twice writes identical bytes.
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
DST = Path("/output/entry.png")


def main() -> None:
    DST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()

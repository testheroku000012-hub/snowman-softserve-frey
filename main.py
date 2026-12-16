#!/usr/bin/env python3
"""Write the entry image to /output/entry.png (stdlib only)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main() -> None:
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    with open(SRC, "rb") as f:
        data = f.read()
    if not data.startswith(b"\x89PNG"):
        raise ValueError("entry.png is not a PNG")
    with open(DST, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()

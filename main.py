#!/usr/bin/env python3
"""2 A.M. Bank Text: a checking account texts its owner after an impulse buy."""
import os

ENTRY = (
    "Hi, it's your checking account: $149 haunted doll at 2:03 a.m., "
    "balance $9.03. If it starts moving tonight, great — it can help "
    "you look for a second job."
)


def main() -> None:
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

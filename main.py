#!/usr/bin/env python3
"""Writes one guilty toaster excuse to /output/entry.txt."""
import os

TEXT = (
    "you haven't emptied my crumb tray since march, so i held your "
    "toast down on 4 an extra minute. consider it rent"
)


def main():
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print("wrote %s (%d chars)" % (path, len(TEXT)))


if __name__ == "__main__":
    main()

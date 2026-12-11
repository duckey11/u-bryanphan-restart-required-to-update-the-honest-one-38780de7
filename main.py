#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest restart-popup line to /output/entry.txt.
Deterministic, no network, no secrets.
"""

import os
import stat

LINE = (
    "Restart required, Priya: in 4 minutes I'll close the unsaved wedding "
    "speech you're giving at tonight's toast, just to move the Settings "
    "icon 2 pixels left."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

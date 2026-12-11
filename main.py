#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest restart-popup line to /output/entry.txt.
Deterministic, no network, no secrets.
"""

import os
import stat

LINE = (
    "Dave hit 'Remind me later' for the ninth time, so Windows restarted "
    "itself mid-sentence and took his 40 unsaved tabs, his spreadsheet, "
    "and his resignation letter."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

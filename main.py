#!/usr/bin/env python3
"""Write the honest restart popup line to /output/entry.txt."""

import os

LINE = (
    "Restart required, Maya. I reboot in 15 seconds; your checkout timer "
    "has 42 seconds left on the 2 front-row tickets you queued 3 hours "
    "for, and this update renames Recycle Bin to Trash. Enjoy row Z."
)


def main() -> None:
    assert len(LINE) <= 199

    output_dir = "/output"
    try:
        os.mkdir(output_dir, 0o755)
    except FileExistsError:
        pass
    else:
        # Only set the mode on a directory this program just created.
        # An existing /output (for example a grader mount) is left alone.
        os.chmod(output_dir, 0o755)

    output_path = os.path.join(output_dir, "entry.txt")
    fd = os.open(output_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, (LINE + "\n").encode("utf-8"))
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()

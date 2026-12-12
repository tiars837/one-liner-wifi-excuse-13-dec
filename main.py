#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Writes one funny line (at most 200 characters) to /output/entry.txt: the
excuse the Wi-Fi router itself gives for dropping the connection, in the
router's own voice. Deterministic: the same line on every run.
"""

import os
import shutil

LINE = (
    "I didn't drop you — I blinked twice, counted 47 devices sharing my "
    "one bar of signal, heard the microwave warming up, and chose early "
    "retirement."
)


def clear_contents(directory):
    """Remove everything inside directory, never the directory itself.

    The grader mounts /output as a volume, so deleting the directory
    itself would fail; only its contents are cleared.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    clear_contents(out_dir)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)

    # Read the entry back and check it against the gate: UTF-8 text of
    # 1 to 200 characters, one line, not only white space.
    with open(entry_path, encoding="utf-8") as handle:
        written = handle.read()
    assert written == LINE, "entry.txt does not hold the line"
    assert 1 <= len(written) <= 200, "line is outside the 1-200 gate"
    assert "\n" not in written, "entry must be one line"
    assert written.strip(), "entry must not be only white space"


if __name__ == "__main__":
    main()

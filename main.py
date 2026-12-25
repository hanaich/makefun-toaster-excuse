#!/usr/bin/env python3
"""Write the toaster's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "You keep stabbing my slots with a fork to fish out stuck toast "
    "while I'm plugged in, so I burned this slice black and let the "
    "smoke alarm call for help."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert "\n" not in LINE, "entry must be exactly one line"
    assert LINE.strip() == LINE and LINE.strip(), "no padding, not blank"
    assert not (LINE.startswith('"') and LINE.endswith('"')), "no wrapping quotes"
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} chars -> {path})")


if __name__ == "__main__":
    main()

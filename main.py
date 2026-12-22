#!/usr/bin/env python3
"""Write one line: the funniest excuse for wearing pajamas all day."""

import os
import stat

LINE = (
    "I wore real pants at 9, my toddler wiped jam down them, "
    "the dog napped on the spare pair, and by noon the pajamas had seniority "
    "— changing now would break the chain of command."
)


def output_dir() -> str:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 200, f"entry must be 1-200 chars, got {len(LINE)}"
    assert LINE.strip(), "entry must not be only whitespace"

    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)  # 0644

    print(f"{len(LINE)} chars")
    print(LINE)


if __name__ == "__main__":
    main()

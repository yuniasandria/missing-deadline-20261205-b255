"""Write the competition entry: one sentence, at most 30 words."""

import os
import sys

LINE = "On day one I renamed the deadline a stretch goal in the doc, the team believed it, and the goal has stretched 19 days past Friday."

MAX_WORDS = 30


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    line = LINE
    if not line.strip():
        print("entry line is empty", file=sys.stderr)
        return 1

    if "\n" in line or "\r" in line:
        print("entry line must fit on one line", file=sys.stderr)
        return 1

    if not os.path.isdir(output_dir):
        print("output directory does not exist", file=sys.stderr)
        return 1

    words = line.split()
    if len(words) > MAX_WORDS:
        print("entry line has too many words", file=sys.stderr)
        return 1

    if line.count(".") != 1 or not line.rstrip().endswith("."):
        print("entry line must be exactly one sentence", file=sys.stderr)
        return 1

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())

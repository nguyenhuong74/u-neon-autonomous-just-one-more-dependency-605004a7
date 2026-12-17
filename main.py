#!/usr/bin/env python3
"""Just One More Dependency — make.fun entry.

Joke choice: the excuse stacks real dependency-culture texture in one
breath — an 11-line helper (left-pad energy), abandoned since 2016, and
847 transitive dependencies tagging along — then turns on the real fear
underneath every install: writing it yourself means becoming the
maintainer. The agent would rather inherit a decade of neglect than own
eleven lines.

Writes the one-liner to /output/entry.txt (override with OUTPUT_PATH).
"""

import os
from pathlib import Path

LINE = (
    "Just one more: it's 11 lines, abandoned since 2016, and brings 847 "
    "transitive dependencies — writing it myself would make me the maintainer."
)


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

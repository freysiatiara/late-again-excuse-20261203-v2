"""Late Again v2 — write the one-line excuse to the output file.

Stdlib only. No network access, no reads outside this repository.
The program prints the line to stdout and writes it to the entry
output path the harness provides.
"""

import os
import sys

LINE = "My calendar auto-scheduled a meeting called 'Be Late' and I didn't want to disappoint it, so I showed up exactly when it expected."


def resolve_output():
    """Pick the output file: explicit env first, then the harness dirs."""
    direct = os.environ.get("ENTRY_OUTPUT")
    if direct:
        return direct
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        folder = os.environ.get(name)
        if folder:
            return os.path.join(folder, "entry.txt")
    return "/output/entry.txt"


def main():
    if not 1 <= len(LINE) <= 140:
        sys.stderr.write("entry line must be 1-140 chars, got %d\n" % len(LINE))
        return 1
    target = resolve_output()
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

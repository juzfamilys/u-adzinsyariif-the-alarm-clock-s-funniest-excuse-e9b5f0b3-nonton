"""Alarm clock excuse entry for make.fun.

Running this script produces entry.txt holding one funny line: the
excuse an alarm clock would give for not waking its owner up on time.
Only the Python standard library is used, so there is nothing to install.
"""

import os
import sys

LINE = "I rang right on time, but your snooze button grabbed me by the bell and refused to let go."
LIMIT = 140
DEFAULT_OUTPUT_DIR = "/output"


def problems_with(text):
    """Collect every way the entry line breaks the bounty rules."""
    issues = []
    if not text:
        issues.append("line is empty")
    if text != text.strip():
        issues.append("line has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        issues.append("line spans more than one line")
    if "  " in text:
        issues.append("line contains a double space")
    if len(text) > LIMIT:
        issues.append(
            "line is %d characters, over the %d limit" % (len(text), LIMIT)
        )
    if not text.endswith("."):
        issues.append("line does not end with a period")
    return issues


def destination_dir():
    """Where entry.txt goes: the grader's directory, or /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR


def write_entry():
    """Validate the line, write it bare, then read it back to confirm."""
    found = problems_with(LINE)
    if found:
        for item in found:
            print("invalid: " + item, file=sys.stderr)
        return 1
    folder = destination_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    with open(path, encoding="utf-8") as handle:
        stored = handle.read()
    if stored != LINE:
        print("round-trip mismatch: entry.txt does not hold the line",
              file=sys.stderr)
        return 1
    print("wrote entry.txt (%d characters)" % len(LINE))
    return 0


def check_only():
    """Validate the line without writing anything, for a quick sanity pass."""
    found = problems_with(LINE)
    if found:
        for item in found:
            print("check failed: " + item, file=sys.stderr)
        return 1
    print("line OK: %d characters, one line, ends with a period" % len(LINE))
    return 0


def main(argv):
    if "--check" in argv:
        return check_only()
    return write_entry()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

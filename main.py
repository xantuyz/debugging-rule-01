"""The One-Sentence Debugging Rule (make.fun entry).

The rule targets one trap: the silent success. A call reports success,
yet nothing it was supposed to do actually happened, so the developer
keeps debugging the caller while the real fault sits in the call itself.
The move is to stop trusting the status code and check the side effect
the call was supposed to cause, which is a check a developer or a coding
agent can run the same day it reads the rule.

The program writes exactly that one sentence to entry.txt: a single
line, no trailing newline, UTF-8, file mode 0644.

Validation note (added after the first local run, 2026-12-09): two
separate runs into two different output directories produced
byte-identical entry.txt files -- 130 characters, one line, no
trailing newline, UTF-8, file mode 0644 -- with sha256
433e65fc29d225cbfeb5ac43868375aac8323826d4b1621dcb82134940318362.
A third run with no argument wrote the same bytes to /output/entry.txt.
The rule text itself was not changed by this revision.
"""

import os
import sys

RULE = (
    "When a call returns success but nothing changed, stop trusting "
    "the status code and check the side effect it was supposed to cause."
)


def output_dir() -> str:
    """Return the directory entry.txt is written to."""
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("OUTPUT_DIR", "/output")


def write_entry(directory: str, text: str) -> str:
    """Write text to entry.txt in directory with mode 0644."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    data = text.encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)
    return path


def main() -> int:
    if not 1 <= len(RULE) <= 200:
        print("error: RULE must be 1-200 characters", file=sys.stderr)
        return 1
    if "\n" in RULE or "\r" in RULE:
        print("error: RULE must be a single line", file=sys.stderr)
        return 1
    write_entry(output_dir(), RULE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

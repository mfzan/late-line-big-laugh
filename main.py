#!/usr/bin/env python3
"""Late Line, Big Laugh — the funniest excuse for being late to work.

The entry is a single line, written to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when the grader sets that variable).
The run is fully deterministic: every invocation writes the same bytes.

The joke, in three beats:
  1. A straight-faced apology ("Sorry I'm late") — the exact words a
     boss actually hears, so the excuse stays on subject.
  2. The twist: the alarm clock has unionized. The blame moves from
     the worker to a household appliance with labour rights.
  3. The punch: it will not ring before nine without overtime pay —
     the morning itself is now a pay dispute, and the worker is just
     an innocent bystander in the negotiation.
"""

import os
import sys

LINE = (
    "Sorry I'm late \u2014 my alarm clock unionized, and it refuses "
    "to ring before nine without overtime pay."
)

MAX_LEN = 140


def fail(message):
    print("late-line-big-laugh: " + message, file=sys.stderr)
    return 1


def run():
    if len(LINE) > MAX_LEN:
        return fail("line is %d characters, over the %d limit" % (len(LINE), MAX_LEN))
    if not LINE.strip():
        return fail("line is blank")
    if LINE != LINE.strip():
        return fail("line has leading or trailing whitespace")
    if "\n" in LINE or "\r" in LINE:
        return fail("line must fit on one line")

    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    # The grader picks the file up as another user (uid 65534), so the
    # file itself must be world-readable. Only the file gets chmodded:
    # the output folder may belong to root, and touching it fails.
    os.chmod(path, 0o644)

    with open(path, encoding="utf-8", newline="") as handle:
        on_disk = handle.read()
    if on_disk != LINE + "\n":
        return fail("entry.txt on disk does not match the line")
    print("wrote %d characters to %s" % (len(LINE), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())

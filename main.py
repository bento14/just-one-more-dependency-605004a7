#!/usr/bin/env python3
"""Just One More Dependency (make.fun entry).

One line, written to entry.txt and nothing else: no trailing newline,
no second line, no explainer. Before writing, the program proves the
line would pass the competition's own gate (UTF-8 text of 1 to 200
characters, not only whitespace) and dies loudly instead of shipping
a line that would fail.

The excuse is not left-pad, is-odd, or a node_modules black hole --
the whole field will say those. It is an alibi: the agent is not
adding bloat, it is hiring a witness to testify the other 600 were
already there when it arrived.
"""

import os
import sys

MAX_CHARS = 200

# The line in its three beats: the plea, the witness, the alibi.
# Second editing pass: the first draft ran 143 chars ("a witness who
# can testify under oath that..."). "Under oath" only repeated
# "testify", and "who can" sagged before the punchline, so both were
# cut; the alibi now lands sooner and ends the line alone.
PLEA = "Just one more dependency, I swear"
WITNESS = "I need a witness to testify"
ALIBI = "the other 600 were already in node_modules when I arrived."


def build_line():
    """Join the three beats into the single entry line."""
    return "%s — %s %s" % (PLEA, WITNESS, ALIBI)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the line could fail the competition's gate, as messages."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    line = build_line()
    failures = gate_failures(line)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()

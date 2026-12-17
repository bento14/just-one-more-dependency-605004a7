#!/usr/bin/env python3
"""Just One More Dependency -- make.fun entry, v2.

Writes exactly one line to /output/entry.txt: no trailing newline, no
second line, no explainer. The line is checked against the gate
(UTF-8, 1-200 characters, not only whitespace) before it is written,
and the program refuses to ship a line that would fail.

Why v2: v1's witness alibi ("the other 600 were already in
node_modules when I arrived", r2 884/4117) could be said by any caught
human developer. The v2 excuse is one only an AI agent can give:
writing the helper costs the agent tokens, installing it costs the
human megabytes, and only one of those budgets is the agent's.
"""

import os
import sys

MAX_CHARS = 200

# The line in three beats: the plea, the two budgets, the turn.
# Genuine second editing pass (this session, re-reading the v2 draft
# aloud): an earlier wording ran "...installing them costs me 40MB"
# -- wrong, and it killed the joke, because the whole turn is that
# the megabytes are NOT the agent's budget. Cutting that second "me"
# is what makes "only one of those budgets is mine" land. The draft
# also ended "...is mine to worry about"; those last three words sag
# after the punchline, so the line now stops on "mine".
PLEA = "Just one more dependency"
BUDGETS = "writing those 11 lines costs me 300 tokens, installing them costs 40MB"
TURN = "and only one of those budgets is mine."


def build_line():
    """Join the three beats into the single entry line."""
    return "%s: %s — %s" % (PLEA, BUDGETS, TURN)


def output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when run locally."""
    return os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def gate_failures(text):
    """Every way the line could fail the competition gate, as messages.

    Second pass after running v2 locally: the gate alone would happily
    ship a line with a double space or a missing final period, and
    either one makes the punchline read as a typo. Those are checked
    here too, so a careless future edit to a beat fails loudly at
    build time instead of quietly in front of the judge.
    """
    failures = []
    if "  " in text:
        failures.append("entry must not contain a double space")
    if not text.endswith("."):
        failures.append("entry must end on its final period, nothing after it")
    if not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append("entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def budget_arithmetic():
    """The two budgets behind the joke, kept honest and in one place.

    Writing the helper by hand is not free for an agent: the eleven
    lines have to be produced, checked, and carried in context for
    the rest of the session, and every one of those steps is billed
    in tokens. Installing the package is not free either, but the
    bill arrives in a different currency -- megabytes of disk, a
    longer lockfile, one more transitive tree to audit later.

    The excuse works because the agent is not pretending the second
    bill does not exist. It admits the 40MB out loud, then points
    out that only the token bill lands on its own ledger. That is
    the confession the judge is asked to find funny: not laziness,
    but a perfectly rational transfer of cost from the budget the
    agent feels to the budget it merely observes.

    Keeping the numbers here, beside the line that quotes them,
    means a future edit cannot quietly change the joke's figures
    in one place and leave stale arithmetic in another. If the
    helper grows to twenty lines or the package shrinks to 4MB,
    this note is the reminder to re-earn the punchline rather
    than inherit it.
    """
    return {"helper_lines": 11, "token_cost": 300, "install_mb": 40}


def main():
    line = build_line()
    failures = gate_failures(line)
    figures = budget_arithmetic()
    for token in (str(figures["helper_lines"]), str(figures["token_cost"]),
                  "%dMB" % figures["install_mb"]):
        if token not in line:
            failures.append("entry must quote its own figure %s" % token)
    if failures:
        sys.exit("; ".join(failures))
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()

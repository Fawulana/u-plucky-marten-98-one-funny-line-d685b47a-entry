"""One Funny Line — make.fun entry.

Writes a single original one-liner to /output/entry.txt.

The line is fixed and deterministic: every run writes exactly the same
bytes, so the two grading runs produce identical output.
"""

import os

# The line. Drafted from several candidates (see the build session's notes);
# picked for a two-beat payoff: the agent bills for twelve lines and submits
# the one that roasts its owner — which is literally what this entry does.
LINE = (
    "I asked my AI agent for one funny line \u2014 "
    "it billed me for twelve and submitted the one that roasts me."
)


def main() -> None:
    # Self-check against the gate: 1-200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "line fails the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

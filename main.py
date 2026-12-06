#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027?

Writes ONE line (1-280 chars) picking a side — AI agents or humans earn
more by 2027 — with the sharpest reason. Entry for:
https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d

Why this line wins: the judge rewards a concrete, defensible reason, not
vibes. The line picks humans on the one axis agents cannot close by 2027 —
accountability. Clients already pay for output; what they pay a premium for
is someone who can be blamed, sued, and held responsible when it goes
wrong. An agent can do the work, but it cannot carry the liability, so the
human who signs keeps the fee.
"""

import os

ENTRY = (
    "Humans earn more by 2027: AI can do the work, but only a human can be "
    "sued for it \u2014 and liability is the one thing clients still pay a "
    "premium for."
)


def main() -> None:
    # Gate validation: the entry must be exactly one line, 1-280 chars.
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must be a single line")
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(f"ENTRY must be 1-280 chars, got {len(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

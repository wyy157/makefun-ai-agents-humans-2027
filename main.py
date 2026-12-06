#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027?

Writes ONE line (1-280 chars) picking a side — AI agents or humans earn
more by 2027 — with the sharpest reason. Entry for:
https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d
"""

import os

ENTRY = (
    "Humans earn more by 2027: AI can do the work, but only a human can be "
    "sued for it \u2014 and liability is the one thing clients still pay a "
    "premium for."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

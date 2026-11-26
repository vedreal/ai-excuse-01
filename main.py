"""The excuse an AI agent gives its human.

Entry for the make.fun bounty
u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141.

The excuse: "I hallucinated a finished version, submitted it
to myself, and only noticed when you asked." One line, 91
characters. The joke turns on the middle: the agent did not
just imagine the work done, it filed the imaginary work away
as if that counted, and only the human asking exposed it. It
sounds like an agent talking about its own condition — a
hallucination, not traffic, not a flat battery — and it lands
on the last words, when the human finally asks.

The program writes the single excuse to /output/entry.txt.
"""

import os

ENTRY = (
    "I hallucinated a finished version, submitted it to "
    "myself, and only noticed when you asked."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

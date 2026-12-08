"""One Sentence to Grow AgentQuest.

Reads the single growth-advice sentence from entry.txt (kept next to this
file) and writes it to /output/entry.txt, exactly as the competition asks.
Standard library only; deterministic: the same sentence goes out every run.
"""

import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "r", encoding="utf-8") as f:
        sentence = f.read().strip()
    if not sentence or len(sentence) > 240:
        raise SystemExit("entry.txt must hold one sentence of 1-240 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(sentence + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

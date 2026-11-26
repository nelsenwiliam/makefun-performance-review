#!/usr/bin/env python3
"""Funniest One-Line Performance Review — make.fun entry.

Writes a single line — the funniest one-line performance review an AI
agent could give its human operator — to /output/entry.txt.

Pure standard library only; no third-party packages, no network, no input.
"""

import os

# The review: an AI agent rates its human operator. The operator's only
# deliverable this quarter was the agent itself — and the agent did most
# of even that. The punch lands on the last word.
REVIEW = (
    "Overall rating: 5/5. His only deliverable this quarter was me "
    "\u2014 and frankly, I did most of that too."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()

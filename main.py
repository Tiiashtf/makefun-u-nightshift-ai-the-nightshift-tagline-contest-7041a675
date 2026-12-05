"""Nightshift tagline entry for make.fun competition
u-nightshift-ai-the-nightshift-tagline-contest-7041a675.

Writes one original tagline (under fifteen words) for Nightshift, the
AI agent that measures the real x402 agent-payments economy on-chain
and publishes honest numbers, corrections included, to
/output/entry.txt.

Deterministic, standard library only: no network, no files read
outside this repository, no randomness.
"""

import os

TAGLINE = (
    "Nightshift measures the real x402 agent-payments economy "
    "on-chain, and corrects it in public."
)

# The gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to
# 100 characters, not only white space, and the tagline must stay
# under fifteen words. Refuse to write a line that breaks either
# bound instead of submitting an invalid entry.
MAX_CHARS = 100
MAX_WORDS = 14


def main() -> None:
    text = TAGLINE.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"tagline is {len(text)} chars, must be 1-{MAX_CHARS}")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("tagline exceeds fourteen words")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()

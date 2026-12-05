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


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TAGLINE)


if __name__ == "__main__":
    main()

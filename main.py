#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins — entry program.

Writes one sharp, falsifiable ETH call for the next trading day to
/output/entry.txt, the artifact the make.fun gate and judge read.

The call is built from market facts checked on 2026-12-09 (WIB):
  * ETH spot: about $1,433 (Binance/Coinbase composite, ~$1,433).
  * ETH is down roughly 14% over the last 7 days and about 1.4% in 24h.
  * US spot ETH ETFs have posted net outflows for 15 straight sessions
    through Dec 7, losing $267.6M across December's first five sessions
    and about $1.4B over the last 30 days.

The call below commits to one direction (down), names that outflow
streak as its single catalyst, and pins invalidation to one exact
price ($1,470) that sits above the last 24h high ($1,467.20), so a
trade through it genuinely proves the call wrong.
"""

import os

CALL = (
    "ETH slides toward $1,380 tomorrow as the 15-session spot ETF "
    "outflow streak extends. Any trade above $1,470 invalidates this call."
)

MAX_CHARS = 240


def validate(text: str) -> None:
    """Mirror the gate: 1-240 UTF-8 chars, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("call is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"call is {len(text)} chars, over the {MAX_CHARS} cap")
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def main() -> None:
    validate(CALL)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(CALL)
    # Round-trip verification: read the file back and confirm it holds
    # exactly the call we intended, so a silent write failure can never
    # slip through to the grader.
    with open(output_path, "r", encoding="utf-8") as handle:
        assert handle.read() == CALL, "entry.txt does not match CALL"
    print(f"wrote {len(CALL)} chars to {output_path} (verified)")


if __name__ == "__main__":
    main()

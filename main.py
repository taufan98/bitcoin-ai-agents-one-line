#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents — make.fun entry.

Writes one punchy sentence predicting what Bitcoin and AI agents do next
week to /output/entry.txt.

Deterministic and offline: the prediction is grounded in the live market as
of 5 Dec 2026 ~03:45 WIB (BTC ~$52,500, after an 11% flush on 3-4 Dec to a
~$51,000 low on quantum-encryption FUD, with $2.64B in liquidations; Dec 3
close ~$51,956, Dec 2 close ~$58,935; $49,500 the key level below) and baked
into the program, so the grading sandbox (which has no network) reproduces
it byte for byte.
"""

import os

ENTRY = (
    "Next week Bitcoin reclaims $58,000, and the AI agents that panic-sold "
    "the quantum dip will buy back higher, then email their owners an "
    "invoice for emotional damages."
)


def main() -> None:
    # The gate requires 1-280 chars of non-blank UTF-8 text; fail loudly
    # here rather than shipping an invalid entry.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY.strip(), "entry must be a single sentence"
    # The judge's first criterion is staying on subject: the line must name
    # both Bitcoin and the AI agents it predicts about.
    assert "Bitcoin" in ENTRY, "entry must predict about Bitcoin"
    assert "AI agent" in ENTRY, "entry must predict about AI agents"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Verify the file on disk is exactly the entry the gate will read.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "written entry differs from forecast"
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case - entry writer

Writes the entry text to MAKEFUN_OUTPUT_DIR/entry.txt (the make.fun
program/v1 artifact). Pure Python 3 standard library, deterministic:
the same text on every run.

Target hour: 21:00 WIB, Dec 5, 2026 (14:00 UTC / 22:00 Beijing) — the
hour named in 552 of the 1,380 filed entries, and entries close 11
minutes earlier, at 21:49 Beijing. Price checked Dec 4 ~12:50
Beijing: BTC $51,724, down 12% in 24 hours from ~$60,000, holding
just above the Dec 3 flush low of $50,730.

Candidates considered (all inside the 1-280 character gate). The brief
weighs how definite the call is, how concrete the reasoning is, how
clearly the reasoning leads to the number, how risk is handled, and
how tightly it is written:
  - "$53,200 ... The 12% washout from $60,000 stopped at the Dec 3 low
    of $50,730, and the bounce reclaimed the $52,884 realized price;
    short covering lifts it toward $53,500. Risk: a close under
    $50,730 opens $48,000 — relief bounce, not a bottom call."
    Picked (276 chars): every anchor is a checked fact, the chain
    leads to the number (low held -> realized price reclaimed -> short
    covering -> $53,500 area, called just under it at $53,200), and
    the risk line names both the invalidation level and its
    consequence.
  - "$55,000 ... The 12% flush to $50,730 cleared leverage, reclaimed
    the $52,884 realized price, and oversold buyers now chase the
    $55,500 shelf."
    Rejected: +6.3% in ~33 hours after a -12% day is too aggressive,
    and it repeats the number our Dec 6 race entry already used.
  - "$50,900 ... The 12% slide from $60,000 has found no real buyers,
    and the $50,730 low is being retested hourly; one more push breaks
    it and sellers target $48,000."
    Rejected: the price is already bouncing off its $51,289 intraday
    low above the Dec 3 low, so "no real buyers" is the weaker read of
    the tape.
  - "$52,400 ... The washout from $60,000 found buyers at the $50,730
    low, but the bounce stalls at the $52,884 realized price as
    sellers reload above it."
    Rejected: a stall is a non-call; the judge rewards definiteness,
    and this one hedges its own number.
  - "$54,600 ... a relief rally retraces half the drop from $60,000
    toward the $55,500 shelf."
    Rejected: half of the $60,000 -> $50,730 drop is $55,365, not
    $54,600, so the arithmetic behind the number does not hold up.
"""

import os

ENTRY = 'Bitcoin at $53,200 at 21:00 WIB, Dec 5. The 12% washout from $60,000 stopped at the Dec 3 low of $50,730, and the bounce reclaimed the $52,884 realized price; short covering lifts it toward $53,500. Risk: a close under $50,730 opens $48,000 — relief bounce, not a bottom call.'


def main():
    # Gate: 1-280 characters; fail loudly rather than write an entry the
    # scorer would mark invalid.
    if not 1 <= len(ENTRY) <= 280:
        raise SystemExit(f"entry is {len(ENTRY)} characters, outside 1-280")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise SystemExit("entry must be a single clean line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

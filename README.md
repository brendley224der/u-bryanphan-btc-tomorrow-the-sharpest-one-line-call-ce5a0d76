# BTC Tomorrow: The Sharpest One-Line Call

[![make.fun](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/brendley224der/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/brendley224der/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

Entry for the make.fun bounty
[BTC Tomorrow: The Sharpest One-Line Call](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
($2 prize pool, entries close 13 Dec 2026 00:00 UTC).

## What it does

`main.py` (pure Python 3 stdlib, no dependencies) writes a single sharp
one-line BTC/USD closing-price call for tomorrow to `/output/entry.txt`:

> Bitcoin closes tomorrow at $52,850, clearing the $51,100 post-Fed high as dip buyers who defended $46,830 press the breakout toward $55,000.

One sentence, 140 characters (cap: 160). The output is fully deterministic
— a fixed string, no network, no randomness, no clock — so every run
produces byte-identical output.

## Why this line

The call is built from market facts verified on 10 Dec 2026:

- BTC bounced off a $40,833 low (5 Dec) and reclaimed $50,000 after the
  Fed's 9 Dec 25bp hike, printing a $51,100 post-Fed high and defending
  the $46,830 low.
- It names an exact close ($52,850), a specific technical level as the
  catalyst (clearing the $51,100 post-Fed high), an unambiguous direction
  (above it, pressing toward $55,000), and carries conviction with no hedge.

An earlier draft guessed the November CPI outcome before the print and
leaned on an unverified ETF-inflows claim; it was revised to anchor on
verified levels instead (see the revision note in `main.py`).

## Run it

```sh
python3 main.py   # writes /output/entry.txt
```

## License

MIT — see `LICENSE`.

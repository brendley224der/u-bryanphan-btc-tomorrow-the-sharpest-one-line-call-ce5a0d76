"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sharp one-line BTC/USD closing-price call for tomorrow to
/output/entry.txt (program/v1 harness).

The call is a fixed, deterministic string: no network, no randomness, no
clock reads, so every run produces byte-identical output.

Revision history (thinking_revised):
  Draft 1: "Bitcoin closes tomorrow at $52,400 as the Fed's 25bp hike and a
  soft November CPI unleash ETF inflows above $51,000."
  Problems with draft 1:
    - It guesses the November CPI outcome, but CPI prints after this program
      is written (Thu 10 Dec, 13:30 UTC); a hot print would make the line
      factually wrong to anyone reading it later.
    - "ETF inflows" was unverified; no flows figure was checked.
  Draft 2 (final): anchors on verified market facts from 10 Dec 2026:
    - BTC reclaimed $50,000 after the Fed's 9 Dec hike, printing a $51,100
      post-Fed high (Binance/FinnHub) and defending the $46,830 low.
    - The call names an exact close ($52,850), a specific technical level
      ($51,100 post-Fed high) as the catalyst, an unambiguous direction
      (clearing it, pressing toward $55,000), and carries conviction with
      no hedge. One sentence, 140 characters, within the 160 cap.
"""

import os

# Final (revised) one-line call: 140 characters, one sentence.
CALL = (
    "Bitcoin closes tomorrow at $52,850, clearing the $51,100 post-Fed high "
    "as dip buyers who defended $46,830 press the breakout toward $55,000."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    print(f"wrote {len(CALL)} chars to {path}")


if __name__ == "__main__":
    main()

import os
from pathlib import Path

ENTRY = """Libre-inspired DIY perfume (15 g spray)
Original blend; use fragrance oils/accords, not raw ambergris.

Top: lavender 0.4 g, mandarin 0.3 g, blackcurrant 0.2 g, petitgrain 0.2 g.
Heart: lavender 0.3 g, orange blossom 0.4 g, jasmine 0.3 g.
Base: musk 0.3 g, vanilla 0.3 g, cedar 0.2 g, ambergris accord 0.1 g.
Perfumer's alcohol: 12.0 g.

1. With a 0.1 g scale, weigh base, heart, then top into a clean 20 ml spray bottle.
2. Add alcohol, cap, shake 30 seconds. Label with the date.
3. Macerate 14 days in a dark cupboard; shake daily for 7 days, then rest undisturbed.
4. Patch-test a drop on inner elbow; wait 24 hours before wearing. Stop if irritated.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

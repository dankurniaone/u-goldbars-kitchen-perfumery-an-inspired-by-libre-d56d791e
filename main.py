import os
from pathlib import Path

ENTRY = """Libre-inspired perfume, 15g spray (20% oils)
My blend, not Libre's formula: cold lavender on top, warm lavender in the heart, orange blossom bridging them.
Top: lavender 0.4g, mandarin 0.3g, blackcurrant 0.2g, petitgrain 0.2g
Heart: lavender 0.3g, orange blossom 0.4g, jasmine 0.3g
Base: musk 0.3g, vanilla 0.3g, cedar 0.2g, ambergris accord 0.1g
Perfumer's alcohol 12.0g
1. Weigh base, heart, top on a 0.1g scale into a 20ml sprayer, taring between.
2. Add alcohol, cap, shake 30 seconds, label with date. Keep from flame.
3. Macerate 14 days in the dark, shake daily week 1. Sniff on paper: day 1 sharp, day 7 floral, day 14 vanilla-musk.
4. One day-14 fix: too soapy add mandarin 0.1g, too sharp add vanilla 0.1g. Rest 3 days.
5. Patch-test inside the elbow, wait 24 hours, stop if it itches.
"""


def main() -> None:
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(Path(env_dir))
    targets += [Path("/output"), Path("output")]
    wrote = False
    for directory in targets:
        try:
            directory.mkdir(parents=True, exist_ok=True)
            (directory / "entry.txt").write_text(ENTRY, encoding="utf-8")
            wrote = True
        except OSError:
            continue
    if not wrote:
        raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()

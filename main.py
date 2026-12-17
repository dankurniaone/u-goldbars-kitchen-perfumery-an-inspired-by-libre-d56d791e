import os

ENTRY = """Libre-inspired kitchen perfume (my own blend, not YSL's formula): one 30g spray, about 15% fragrance.
Tare the bottle on a 0.1g scale and weigh in, using a clean pipette per oil:
Base: vanilla absolute 0.6g, white musk accord 0.5g, cedarwood oil 0.4g, ambroxan (ambergris accord) 0.2g.
Heart: orange blossom absolute 0.5g, jasmine absolute 0.3g.
Top: lavender oil 1.0g, mandarin oil 0.6g, petitgrain oil 0.4g, blackcurrant bud absolute 0.1g.
Add perfumer's alcohol 25.4g. Cap, shake 30s, keep dark/cool 14 days, shaking daily in week one. Keep from flame. Lavender-citrus opens into white flowers over vanilla-musk; moderate sillage, about 4-6 hours on skin.
Label/date it. Patch-test inner elbow once, wait 24h; skip wearing if it itches, burns, or reddens. Allergens: linalool, limonene."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

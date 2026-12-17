import os

# Original inspired-by blend (not Libre's formula), 10.00 g total.
TEXT = """Kitchen Libre-inspired perfume, one 10 g bottle (original recipe)
Base: musk oil 0.35 g, vanilla absolute 0.25 g, cedarwood oil 0.20 g,
ambroxan (ambergris-style) 0.15 g. Heart: lavender oil 0.70 g, orange
blossom absolute 0.45 g, jasmine absolute 0.30 g. Top: mandarin oil
0.35 g, petitgrain oil 0.25 g, blackcurrant bud absolute 0.10 g.
Plus perfumer's alcohol 6.90 g.
Weigh base, then heart, then top into a clean glass vial; add alcohol,
cap and shake 30 seconds. Macerate 14 days in a dark cupboard, shaking
daily, then rest 48 hours and paper-filter into a 10 ml spray bottle.
Patch-test one spray on your inner elbow, wait 24 hours, and skip it
if the skin itches or reddens."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)

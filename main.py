import os

ENTRY = (
    "Spread 1 tsp mayo per outer side of two 1/2-in sourdough slices, fill with "
    "1 oz grated cheddar and 1 oz sliced Gruyere, skillet low, lid on 2 min/side "
    "to melt, lid off 1 min/side till golden crisp."
)

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)

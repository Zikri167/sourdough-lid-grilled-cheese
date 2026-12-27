import os

ENTRY = (
    "Spread 1 tsp mayo outside each 1/2-in sourdough slice, fill with "
    "1.5 oz grated cheddar and 1 oz sliced Gruyere, cook in a skillet on low, "
    "lid on 2 min/side to melt, lid off 1 min/side until deep-golden and crisp."
)

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)

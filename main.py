"""Parmesan-Crust Grilled Cheese — one-line recipe entry (199 characters).

Mayo edge-to-edge plus a Parmesan dust builds the crackling crust; the lid
melts the Gruyère–cheddar on side one, then flipping open crisps side two
without trapping steam against the crust.
"""

import os

ENTRY = (
    "Spread 1 tsp mayo/side edge-to-edge on two 1/2-inch sourdough slices, "
    "dust 1 tbsp Parmesan, fill 3 oz grated Gruyère–cheddar (2:1), "
    "lid medium-low 4 min, flip open 3 min, rest 1 min: crackling crust."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

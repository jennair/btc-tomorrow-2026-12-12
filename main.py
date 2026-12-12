"""Entry for the make.fun bounty "BTC Tomorrow: The Sharpest One-Line Call".

Writes the one-line entry to <OUTPUT_DIR>/entry.txt.
The entry is 158 characters, inside the 1-160 gate.
"""

import os

# Sunday close call anchored to Friday's verified $46,802 close; the single
# catalyst is Fidelity FBTC's two consecutive outflow prints ($121.4M, $41.2M).
TEXT = "BTC closes Sunday at $46,380, below Friday's $46,802 close, as Fidelity's FBTC $121.4M Friday outflow, after Thursday's $41.2M exit, keeps sellers in control."

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()

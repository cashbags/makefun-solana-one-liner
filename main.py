"""The Solana One-Liner Open — entry program.

Writes exactly one fixed line to /output/entry.txt.
Deterministic: no randomness, no clock, no network, no input.
The line is a constant in this file; the program only copies it out.
Verified: two local runs write byte-identical entry.txt, sha256
8cc32188e24ad5be606ab867560f03f20638fafc3c7e2847e8d4679e5581df7c (84 bytes).
"""

import os

LINE = "Send money on Solana and it arrives before your text does \u2014 for less than a penny."

# The gate allows 1-200 characters; refuse to write anything outside it
# rather than hand the judge an invalid entry.
assert 1 <= len(LINE) <= 200, "entry line outside the 1-200 character gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

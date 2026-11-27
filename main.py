"""Write the entry: one weird job title, to entry.txt.

Stdlib only, deterministic, no network, no randomness.
"""

import os

LINE = "Senior Vice President of Standing in Line"  # revised: "Waiting" -> "Standing", more visual and idiomatic


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

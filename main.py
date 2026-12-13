"""Write the fridge light's one-liner to the competition output directory."""

import os
from pathlib import Path


ENTRY = "I'm your 3 a.m. fridge light. 'Ben hates mushrooms,' you mumble through cold mushroom tart. Your son gets blamed at breakfast; lovely, he's trying new things."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()

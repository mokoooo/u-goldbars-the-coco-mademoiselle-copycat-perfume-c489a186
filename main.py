#!/usr/bin/env python3
"""Write a beginner DIY perfume recipe to entry.txt.

Deterministic, standard library only, no network access.
"""

import os
import stat
from pathlib import Path

RECIPE = """Citrus Veil: an original, Coco Mademoiselle-inspired DIY perfume made in two stages so citrus stays bright.
Need: 10 ml spray bottle, small glass, funnel, droppers, 9 ml perfumer's alcohol.
Drops (20 ≈ 1 ml):
Base: patchouli oil 2, vetiver oil 1, vanilla fragrance oil 2, white musk fragrance oil 3.
Heart: May rose absolute 2, jasmine absolute 2, lychee fragrance oil 2.
Top, added last: Sicilian orange oil 3, FCF bergamot oil 3.
1. Add base+heart drops to the glass; lychee is the juicy citrus–rose bridge. Swirl, rest 30 min.
2. Stir in alcohol.
3. Add orange+bergamot last, as a citrus veil; swirl gently.
4. Pour into bottle (~10% eau de parfum). Rest overnight, use next day; shake before spraying.
Safety: patch test; flammable—no flames; avoid eyes/broken skin; keep from children.
"""


def main() -> None:
    text = RECIPE.strip() + "\n"
    if not text.strip():
        raise ValueError("recipe must not be blank")
    if len(text) > 800:
        raise ValueError(f"recipe is {len(text)} characters; limit is 800")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(text, encoding="utf-8")
    os.chmod(entry, 0o644)
    assert stat.S_IMODE(entry.stat().st_mode) == 0o644


if __name__ == "__main__":
    main()

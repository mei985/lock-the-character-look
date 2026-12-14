#!/usr/bin/env python3
"""Lock the Character, Lock the Look entry.

Writes the entry text to ``entry.txt`` inside the chosen output
directory: the first command-line argument when present, otherwise
the ``OUTPUT_DIR`` environment variable, falling back to ``/output``.
"""

import os
import sys
from pathlib import Path

ENTRY = "LOCK-THE-LOOK FORMULA. 1) Reference sheet first: front/side/back, 6 expressions, palette hexes, outfit, proportions; name 5 identity anchors (face shape, hair silhouette, signature colour, outfit, prop) and repeat them verbatim in every prompt. 2) Shot template: '[ANCHORS], [action], [expression], [camera: lens+move], [lighting], [style tag], negative: morphing, extra fingers, outfit change, text'. 3) Continuity: same seed, first-frame reference image per scene, LoRA/adapter if supported, fixed wardrobe/prop/background list, match cuts on movement. 4) Sound: one voice profile (age, accent, pace), record dialogue before animating, lip-sync to phonemes, room tone + music at -18 LUFS under voice. 5) QC: upscale, interpolate to 24fps, fix flicker/face drift frame-by-frame, export H.264. 6) Fixes: face drifts -> stronger reference weight; outfit swaps -> restate anchors; voice shifts -> reuse the same voice clone and settings."
LIMIT = 1000


def check(line: str) -> None:
    """Enforce the entry gate: non-empty and at most LIMIT characters."""
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} characters; limit is {LIMIT}")


def main() -> int:
    check(ENTRY)
    output_dir = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

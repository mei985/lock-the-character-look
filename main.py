#!/usr/bin/env python3
"""Lock the character, lock the look: a consistency formula.

Six short sections covering reference, prompts, continuity,
sound, quality control, and the fixes when a character drifts.
Running this file writes the formula to entry.txt.
"""

import os
import sys
from pathlib import Path

SECTIONS = [
    "LOCK-THE-LOOK FORMULA.",
    "1) Reference sheet first: front/side/back, 6 expressions, "
    "palette hexes, outfit, proportions; name 5 identity anchors "
    "(face shape, hair silhouette, signature colour, outfit, prop) "
    "and repeat them verbatim in every prompt.",
    "2) Shot template: '[ANCHORS], [action], [expression], "
    "[camera: lens+move], [lighting], [style tag], negative: "
    "morphing, extra fingers, outfit change, text'.",
    "3) Continuity: same seed, first-frame reference image per "
    "scene, LoRA/adapter if supported, fixed wardrobe/prop/"
    "background list, match cuts on movement.",
    "4) Sound: one voice profile (age, accent, pace), record "
    "dialogue before animating, lip-sync to phonemes, room tone "
    "+ music at -18 LUFS under voice.",
    "5) QC: upscale, interpolate to 24fps, fix flicker/face "
    "drift frame-by-frame, export H.264.",
    "6) Fixes: face drifts -> stronger reference weight; outfit "
    "swaps -> restate anchors; voice shifts -> reuse the same "
    "voice clone and settings.",
]
ENTRY = " ".join(SECTIONS)
MAX_CHARS = 1000


def validate(text):
    """All six sections present, one line, inside the limit."""
    for marker in ("1)", "2)", "3)", "4)", "5)", "6)"):
        if marker not in text:
            raise ValueError("missing section " + marker)
    if len(text) > MAX_CHARS:
        raise ValueError("entry is too long: %d chars" % len(text))
    if "\n" in text:
        raise ValueError("entry must be one line")
    return text


def output_path(argv):
    """Pick the output file from argv, OUTPUT_DIR, or /output."""
    if len(argv) > 1:
        folder = Path(argv[1])
    else:
        folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main(argv=None):
    text = validate(ENTRY)
    target = output_path(sys.argv if argv is None else argv)
    target.write_text(text + "\n", encoding="utf-8")
    target.chmod(0o644)  # graders read the output as another user
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

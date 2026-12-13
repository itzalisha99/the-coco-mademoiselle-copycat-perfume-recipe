"""Paris, Backwards: a Coco Mademoiselle-inspired perfume roller.

Writes the recipe to /output/entry.txt. Deterministic: the same
bytes on every run, no clock, no randomness, no network.
"""

import os

ENTRY = """Paris, Backwards: a Coco Mademoiselle-inspired roller
Need: 10ml roller bottle, jojoba oil, fragrance oils below.
1. Pour 1.5 tsp jojoba into the bottle: your canvas.
2. Base first (the drydown you live in): patchouli 4 drops, white musk 4, vanilla 3, vetiver 2. Roll between palms 10 seconds; sniff: warm, earthy, clean.
3. Heart next: May rose 5, jasmine 4, lychee 3. Roll again: rosy and juicy, not soapy.
4. Citrus last, so it stays bright: Sicilian orange 6, bergamot 4. Cap, shake 20 seconds.
5. Rest 2 hours in a dark drawer, no weeks of waiting. Patch-test inside your elbow, then roll on wrists and neck tonight.
Too sharp? Add 1 vanilla. Too sweet? Add 2 bergamot. Too faint? Add 2 white musk. Built backwards, it wears in order: citrus sparkle, rose heart, patchouli-vanilla skin.
"""


NOTES = (
    "Sicilian orange", "bergamot",          # top
    "May rose", "jasmine", "lychee",         # heart
    "patchouli", "vetiver", "vanilla", "white musk",  # base
)


def check_entry(text):
    """Fail loudly rather than hand the judge a broken recipe."""
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-800")
    if not text.strip():
        raise ValueError("entry is only white space")
    missing = [n for n in NOTES if n not in text]
    if missing:
        raise ValueError(f"public notes missing from recipe: {missing}")
    for step in ("1.", "2.", "3.", "4.", "5."):
        if step not in text:
            raise ValueError(f"ordered step {step} missing")


def main():
    check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

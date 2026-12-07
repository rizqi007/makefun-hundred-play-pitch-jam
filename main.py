#!/usr/bin/env python3
"""Squeegee Heights -- make.fun "The Hundred-Play Pitch Jam" entry.

Writes exactly four lines of plain text to /output/entry.txt.
Python 3 standard library only. No network, no file reads.
Deterministic: the same four lines on every run.
"""

import os

ENTRY_LINES = [
    "Squeegee Heights",
    "You wash skyscraper windows from a rope forty floors up, and the grime keeps spelling out messages meant only for you.",
    "In the first thirty seconds you swing down past the 40th floor, squeegee one cloudy pane clean in one long streak, and find a child's handprint pressed into the dust — then a gust shoves your platform sideways and a pigeon steals your sponge.",
    "Every run reshuffles the building: new grime pictures, new hidden messages, new wind gusts and pigeon ambushes, so no two descents ever play the same — and each clean window reveals one more line of the stranger's story, pulling you back to finish it.",
]


def main():
    os.makedirs("/output", exist_ok=True)
    text = "\n".join(ENTRY_LINES) + "\n"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

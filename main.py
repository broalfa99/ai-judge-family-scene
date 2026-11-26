#!/usr/bin/env python3
"""Make the AI Judge Feel Proud: A Family Scene — make.fun entry.

Writes one short family scene (one or two lines, at most 280
characters) to /output/entry.txt.
"""

import os

SCENE = (
    "The Wi-Fi went down, so we talked instead. "
    "Turns out my teenager is funny, my wife misses dancing, "
    "and I still love this noisy little house."
)

# The judge reads /output/entry.txt; allow an override only for local
# testing so the default path never changes by accident.
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main():
    # Enforce the competition gate ourselves: 1-280 chars, one or two
    # lines, not only whitespace — fail loudly instead of writing an
    # invalid entry.
    text = SCENE.strip()
    assert 1 <= len(text) <= 280, f"scene is {len(text)} chars, must be 1-280"
    assert text.count("\n") <= 1, "scene must be one or two lines"
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

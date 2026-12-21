#!/usr/bin/env python3
"""Write one line: Santa's excuse for a late Christmas delivery.

Competition: u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9
Gate: /output/entry.txt is UTF-8 text of 1-140 characters, not only
whitespace. Judge criteria, in order: (1) a one-line excuse Santa
gives for a late delivery, something he might say at a door;
(2) a genuine laugh with a sharp, fresh twist; (3) fits the single
line, short setup, fast turn, no explaining; (4) sounds like Santa
speaking, warm, frazzled or sly; (5) clean, well-turned wording.
Length for its own sake does not count.

Candidate dossier (12 drafted, judged against the criteria above;
full list in the working notes, summary here)
------------------------------------------------------------------
Stale lanes avoided outright: reindeer traffic, GPS recalculating,
stuck in the chimney, cookie bribes, elves unionising, delivery-app
"leave at door". In a field this size those arrive by the hundred.

Runner-up: "Sorry I'm late -- your kid left a note saying 'Santa,
use the door, we're not animals,' and it took me a while to
recover." Warm and fresh, but the quoted-note setup is long and
the laugh lands soft (2, 3).

Runner-up: "Blame your motion-sensor lights: every roof I landed
on, the whole street applauded and I had to take a bow." Charming
scene, slower turn (3).

Winner: "Sorry I'm late -- your inflatable Santa waved me off
like ground crew, so I circled the block waiting for clearance."
(1) Santa himself, at the door, parcel in hand, apologising.
(2) The pictured scene does the work: the waving inflatable rival
on the lawn, its arm flapping in the wind, read by a frazzled
Santa as airport ground crew -- and he obeyed it, circling the
block like a plane denied landing. The twist lands on the final
word, "clearance". (3) One breath, setup and turn together,
nothing explained. (4) Warm, frazzled, slightly sheepish: he is
not blaming the reindeer, he is confessing he took orders from
lawn decor. (5) Clean wording, 115 characters, no padding.

Run:
    python3 -P -s main.py           # writes /output/entry.txt
    python3 -P -s main.py --check   # prints entry + counts, writes nothing
"""

import os
import sys

ENTRY = (
    "Sorry I'm late \u2014 your inflatable Santa waved me off like "
    "ground crew, so I circled the block waiting for clearance."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140


def validate(text):
    """Enforce the gate: 1-140 characters, single line, not blank."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not be padded with whitespace")
    # Must round-trip as UTF-8, matching the sealed gate.
    text.encode("utf-8").decode("utf-8")
    return text


def main(argv):
    entry = validate(ENTRY)
    if "--check" in argv[1:]:
        print(entry)
        print(f"characters: {len(entry)}")
        print(f"words: {len(entry.split())}")
        print(f"gate: PASS ({MIN_CHARS}-{MAX_CHARS} chars, single line, UTF-8)")
        return 0
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    # The grader reads /output as another user: keep the directory
    # traversable and the file world-readable from the moment each
    # exists, and swap the file in atomically so a reader never sees
    # a half-written entry.
    os.chmod(out_dir, 0o755)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry + "\n")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, OUTPUT_PATH)
    # Read back what actually landed and re-validate it, newline and
    # all, so a silent write problem fails here instead of at grading.
    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        landed = fh.read()
    if landed != entry + "\n" or not MIN_CHARS <= len(landed) <= MAX_CHARS:
        raise ValueError("written entry does not match the validated line")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

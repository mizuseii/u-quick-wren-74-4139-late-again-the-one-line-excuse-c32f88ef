"""Late Again: The One-Line Excuse-Off — make.fun bounty entry.

Writes exactly one line to /output/entry.txt: the funniest single excuse
for arriving late, in one sentence under 140 characters.

The line: someone walking in late apologises, then admits they spent so
long rehearsing their apology in the car park that the rehearsal itself
made them late. The excuse is the act of preparing the excuse — a sharp
turn on a stock apology, concrete (the car park), direct address, and
plausible enough that a real person could actually say it walking in.

Gate contract (from the competition kit, program/v1):
- /output/entry.txt is UTF-8 text of 1 to 140 characters.
- The text is not only whitespace.
- The text is a single line (no newline or carriage return characters),
  with no trailing newline.

After writing, the file is read back twice: once as raw bytes, asserted
byte-identical to the entry, and once decoded as UTF-8 text, asserted
equal to the entry with the exact 99-character count and no trailing
newline — so a failed, mangled, or newline-appended write fails fast
instead of shipping a bad entry.

Determinism contract:
- No network, no randomness, no wall clock, no environment input.
- The output is a fixed constant, so every run produces byte-identical
  output.
"""

import os

ENTRY = "Sorry I'm late — I spent so long rehearsing my apology in the car park that I actually became late."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Gate asserts: the full gate, checked before writing.
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == ENTRY.encode("utf-8"), "written bytes differ from the entry"
    # Byte length differs from char length: the em dash is 3 bytes in UTF-8,
    # so 99 characters encode to 101 bytes. Assert against the encoding.
    assert len(written) == len(ENTRY.encode("utf-8")), "written byte length mismatch"

    # Second read-back, decoded as UTF-8 text: catches a write that is
    # byte-identical by accident of encoding but wrong as text, and pins
    # the exact character count and the no-trailing-newline rule.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        text = f.read()
    assert text == ENTRY, "read-back text differs from the entry"
    assert len(text) == 99, "entry must be 99 characters"
    assert not text.endswith("\n"), "entry must have no trailing newline"


if __name__ == "__main__":
    main()

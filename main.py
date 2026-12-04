"""The One Percent Excuse V3 — main.py

Writes exactly one line to entry.txt: the excuse this laptop gives as
it dies at one percent battery. Stdlib only, no network, no input files.
Angle (new mechanism family, not the V2 hotspot family): the laptop
dismantles itself to survive — it sells its own keyboard keys one by
one for its last percent, and the sale of the letter E is what finishes
it, because without E it cannot even spell the word for what happened
to it. One sentence, first person, exact price, concrete object.
"""

import os

LINE = (
    "I sold my last 1% key by key, and when the letter E went for "
    "three cents I realised I can't even spell 'dead'."
)


def check(line):
    """Zero-defect self-check against the gate in RULES.txt."""
    encoded = line.encode("utf-8")
    if encoded.decode("utf-8") != line:
        raise ValueError("entry is not clean UTF-8 text")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry length %d is outside the 1-200 gate" % len(line))
    if not line.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(encoded) != len(line):
        raise ValueError("entry must be plain ASCII-range text")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "wb") as handle:
        handle.write(LINE.encode("utf-8"))
    os.chmod(target, 0o644)
    print("wrote %d bytes to %s" % (len(LINE.encode("utf-8")), target))


if __name__ == "__main__":
    main()

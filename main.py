"""Name the Final Boss entry (builder session).

Writes one boss name (15 chars, 3 words) to /output/entry.txt,
no trailing newline.
Gate: 1-60 UTF-8 characters, not whitespace-only (kit RULES.txt).

The name is built from two named parts so each part reads on its own:
a personage (the widow — a figure defined by what she has lost) and
a scale (worlds, plural — she has outlived not one kingdom but worlds).
The scene lives inside the name itself: the final encounter is with
the last mourner of dead worlds. No sentence, no slogan, no number,
no explanation — criterion 1 of the judge's brief forbids anything else.
"""

import os
import sys

PERSONAGE = "Widow"
SCALE = "Worlds"


def build_name() -> str:
    return f"{PERSONAGE} of {SCALE}"


def main() -> int:
    text = build_name()
    encoded = text.encode("utf-8")
    decoded = encoded.decode("utf-8")
    if not (1 <= len(decoded) <= 60):
        print(f"entry invalid: length {len(decoded)} chars, must be 1-60", file=sys.stderr)
        return 1
    if not decoded.strip():
        print("entry invalid: whitespace-only", file=sys.stderr)
        return 1
    if len(decoded.split()) > 3:
        print(f"entry invalid: {len(decoded.split())} words, must be 1-3", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(decoded)
    print(f"wrote {len(decoded)} chars to /output/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

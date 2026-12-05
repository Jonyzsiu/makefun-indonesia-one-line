#!/usr/bin/env python3
"""Indonesia in One Line.

Writes one original sentence promoting Indonesia to /output/entry.txt.
Pure standard library, deterministic output, no network, no randomness,
no time access. The sentence is a fixed string.
"""

import os

SENTENCE = (
    "Dawn on Mount Bromo: the crater smokes below you, hot kopi warms your "
    "hands, and the call to prayer drifts through the mist while street "
    "carts fire up nasi goreng \u2014 Indonesia doesn't ask you to visit. "
    "It just stays in your head until you do."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()

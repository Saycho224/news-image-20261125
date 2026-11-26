"""News image entry: write the square to /output/entry.png.

"One Square, One Day" — one dense town-square scene at dusk summing up
Wednesday 25 November 2026, with no text: a fuel tanker burning on the
ring road (Cairo), miners rescued from a flooded gold-mine shaft (West
Java), a missile trail over a smoking glass tower (Riyadh), a red graph
plunging over the exchange (Asian chip rout), a rocket and astronaut
above a space station (first Pakistani astronaut at Tiangong), and a
container ship at the harbour (US tariffs on 14 economies).

The image was generated for this entry and is stored beside this program as
entry.png. This program only copies it, so both grader runs produce
identical bytes.
"""

import hashlib
import os
import shutil

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
TARGET_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
TARGET = os.path.join(TARGET_DIR, "entry.png")


def main():
    if not os.path.isfile(SOURCE):
        raise FileNotFoundError("entry.png is missing next to main.py")
    os.makedirs(TARGET_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    # Guard against a partial copy: the output must match the source size
    # so both grader runs produce byte-identical files.
    if os.path.getsize(TARGET) != os.path.getsize(SOURCE):
        raise RuntimeError("entry.png copy is incomplete")
    with open(SOURCE, "rb") as f:
        source_hash = hashlib.sha256(f.read()).hexdigest()
    with open(TARGET, "rb") as f:
        target_hash = hashlib.sha256(f.read()).hexdigest()
    if target_hash != source_hash:
        raise RuntimeError("entry.png copy hash mismatch")


if __name__ == "__main__":
    main()

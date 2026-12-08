"""Write one GPS line for a hopelessly lost driver to /output/entry.txt."""

import os
from pathlib import Path


def build_line() -> str:
    # Calm navigation instruction, delivered with total confidence:
    # a perfectly ordinary distance and direction, aimed at water.
    instruction = "Continue straight for two miles, then turn left into the lake"
    # The machine calmly reclassifies the car instead of admitting error,
    # which is funnier than apologising: the route was never wrong.
    reassurance = "don't worry, I've switched us to boat mode"
    # Deadpan GPS closer: the ETA is still quoted to the minute.
    eta = "your arrival time is still 6:42"
    return f"{instruction} \u2014 {reassurance}, and {eta}."


def main() -> None:
    line = build_line()
    assert "\n" not in line
    assert 1 <= len(line) <= 200, len(line)
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(line + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("./output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()

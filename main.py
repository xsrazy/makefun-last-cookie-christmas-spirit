"""One-line excuse for taking the last cookie.

The joke reframes eating the last cookie as an act of mercy. The
speaker is not greedy, just faster than the family ritual of sawing
one cookie into six crumbs and calling that sharing. By eating it
whole, the speaker saves everyone from the performance of fairness
where nobody gets a real bite but everybody has to act grateful in
the name of Christmas spirit. The excuse sounds selfish for half a
second, then lands as the only honest option on the plate.
"""

import os
import sys
from pathlib import Path

LINE = (
    "I ate it before the family could cut it into six pieces "
    "and call that Christmas spirit."
)
MAX_CHARS = 120
EXPECTED_CHARS = 87


def validate(line: str) -> None:
    if not line:
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    if len(line) != EXPECTED_CHARS:
        raise ValueError(
            f"entry must be exactly {EXPECTED_CHARS} chars, got {len(line)}"
        )
    # Round-trip through UTF-8 so a broken encoding fails here, not later.
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("entry must round-trip as UTF-8")


def main() -> int:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    os.chmod(out_dir, 0o755)
    out_file = out_dir / "entry.txt"
    out_file.write_bytes((LINE + "\n").encode("utf-8"))
    os.chmod(out_file, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())

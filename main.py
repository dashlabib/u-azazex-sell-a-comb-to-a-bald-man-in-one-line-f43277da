"""Sell a Comb to a Bald Man in One Line — entry program.

Writes a single sales line to /output/entry.txt. The pitch sells an absurd
product to the buyer who needs it least: designer sunglasses to a mole,
an animal that spends its entire life underground and never once sees
the sun — so the UV protection is flawless, and entirely pointless.

The offer is played dead straight — a genuine price, a genuine reason —
and the absurdity only surfaces in the final words.
"""

import os
import sys
from pathlib import Path

# The entry: one line, at most 199 characters, no trailing newline.
SALES_LINE = (
    "Designer sunglasses for a mole \u2014 $24.99, full UV protection "
    "for a life spent entirely underground."
)

MAX_CHARS = 199


def validate_sales_line(line: str) -> None:
    """Enforce the bounty gate: 1-199 characters, not only white space,
    and a single line with no line breaks inside it."""
    if not line or len(line) > MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main() -> int:
    validate_sales_line(SALES_LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(SALES_LINE, encoding="utf-8")
    # Read the file back and confirm it holds exactly the line above.
    landed = target.read_text(encoding="utf-8")
    if landed != SALES_LINE:
        raise ValueError("read-back mismatch: entry.txt differs from the line")
    print(f"wrote {len(SALES_LINE)} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

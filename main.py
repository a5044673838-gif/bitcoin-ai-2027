#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Standard library only.
"""

import os

LINE = "By October 2027, AI data centers will mine 25% of all new Bitcoin, and BTC will close the year above $250,000."


def main() -> None:
    # Gate: the entry must be 1-180 characters, a single line, no padding.
    assert 1 <= len(LINE) <= 180, f"entry must be 1-180 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not have leading/trailing whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()

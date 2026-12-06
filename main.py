#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single original roast of a messy codebase to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic: the same line every run.

The roast: an `|| true` slipped into the auth layer as a "temporary" fix in
2021 now guards every admin route in production, and it has never once
said no. The gate check below fails loudly instead of writing an entry
the scorer would reject, so a bad edit can never silently ship.
"""

import os

ROAST = (
    "Somewhere in the auth layer, an `|| true` added as a 'temporary' fix "
    "in 2021 still guards every admin route, and it has never once said no."
)


def main() -> None:
    if not 1 <= len(ROAST) <= 180:
        raise ValueError(f"roast is {len(ROAST)} chars, must be 1-180")
    if ROAST.strip() != ROAST or "\n" in ROAST:
        raise ValueError("roast must be a single line with no wrapping whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()

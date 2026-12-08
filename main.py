#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence naming the single best real-world upgrade that
turns a packet of instant noodles into a restaurant-grade bowl.

Stdlib only, no network, deterministic output.
"""

import os
import sys

ENTRY = (
    "Simmer a parmesan rind in the broth until it melts into salty, nutty "
    "silk that lacquers every noodle and smells of a kitchen that cooked "
    "all afternoon."
)

MAX_CHARS = 180


def validate(text: str) -> None:
    """Check the 1-180 character gate before writing."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())

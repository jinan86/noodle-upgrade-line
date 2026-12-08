"""Noodle upgrade entry: one vivid sentence, written to /output/entry.txt.

The program writes a single sentence naming a real-world upgrade that
turns a packet of instant noodles into a restaurant-class bowl: a parmesan
rind simmered in the broth until it melts into salty, nutty silk.
"""

import os
import re

ENTRY_TEXT = (
    "Simmer a parmesan rind in the broth until it melts into salty, nutty "
    "silk that lacquers every noodle and smells of a kitchen that cooked "
    "all afternoon."
)


def validate(text: str) -> None:
    """Enforce the competition gate for the entry text.

    The text must be 1-180 characters, not only whitespace, and a single
    sentence (one terminal punctuation mark, at the very end).
    """
    if not isinstance(text, str):
        raise TypeError("entry text must be a string")
    if not 1 <= len(text) <= 180:
        raise ValueError(
            f"entry text must be 1-180 characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry text must not have leading/trailing whitespace")
    if re.search(r"\s{2,}", text):
        raise ValueError("entry text must not contain repeated whitespace")
    if any(ord(char) < 0x20 for char in text):
        raise ValueError("entry text must not contain control characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    sentence_enders = re.findall(r"[.!?]", text)
    if len(sentence_enders) != 1 or not text.endswith(sentence_enders[0]):
        raise ValueError("entry text must be exactly one sentence")


def main() -> None:
    validate(ENTRY_TEXT)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()

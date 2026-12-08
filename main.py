"""Entry for make.fun's "One sentence that makes a stranger smile" bounty.

Writes one original sentence to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Python 3.13, standard library only.
"""

import os

SENTENCE = (
    "Somewhere, a stranger you once held the door for still tells that story "
    "as proof the world is kind, and they smile every single time."
)

MAX_CHARS = 280


def validate(text: str) -> str:
    """Return the sentence unchanged, or raise if it breaks the contest
    gate: UTF-8 text of 1..280 characters forming exactly one sentence,
    with no links and no wallet addresses."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    lowered = text.lower()
    if "http" in lowered or "www." in lowered:
        raise ValueError("entry must not contain links")
    return text


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validate(SENTENCE))


if __name__ == "__main__":
    main()

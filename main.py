"""One-Star Review, Written by the Cat.

Writes one original one-star review, in a cat's voice, complaining about
the owner working from home, to /output/entry.txt.
"""

import os

ENTRY = (
    "One star. My human has been 'working from home' for six months and "
    "still thinks my 3 a.m. zoomies are a scheduling conflict, not a "
    "performance review. He moved my favorite sunspot chair to make room "
    "for a second monitor, so now I supervise his spreadsheets from the "
    "router, where the Wi-Fi is warm and the respect is zero."
)


def _sentence_count(text):
    # "3 a.m." contains periods that are not sentence ends.
    normalized = text.replace("a.m.", "am").replace("p.m.", "pm")
    return sum(1 for part in normalized.split(".") if part.strip())


def main():
    if not 2 <= _sentence_count(ENTRY) <= 3:
        raise ValueError(f"Entry must be 2-3 sentences, got {_sentence_count(ENTRY)}")
    if len(ENTRY) > 500:
        raise ValueError(f"Entry is too long: {len(ENTRY)} characters, must be <= 500")
    if "\n" in ENTRY:
        raise ValueError("Entry must be a single paragraph")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

"""Pitch the 1 kg High-Protein Pizza — make.fun entry.

Writes a single 1 kg high-protein pizza pitch (1-600 characters, UTF-8,
no trailing newline) to /output/entry.txt.
"""

import os

ENTRY = (
    "One kilo, 130 grams of protein, zero compromise. "
    "Mix 250g Greek yogurt with 250g self-raising flour for a crust "
    "that actually chews like pizza, spread 150g passata, load 150g "
    "shredded chicken and 150g mozzarella, then bake 15 minutes in a "
    "home oven at 220\u00b0C until the cheese bubbles and the edges go "
    "golden. It eats like a Friday-night pizza and lifts like a gym "
    "session \u2014 the cheat meal that counts as meal prep."
)


def main():
    text = ENTRY
    if not 1 <= len(text) <= 600:
        raise ValueError("entry must be 1-600 characters, got %d" % len(text))
    if text != text.strip():
        raise ValueError("entry must have no leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single pitch with no newlines")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()

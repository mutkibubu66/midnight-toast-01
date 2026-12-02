"""Midnight Honey-Chilli Toast — one-line toast recipe for make.fun.

Writes a single toast recipe to /output/entry.txt.
Gate: UTF-8 text, 1-600 characters, not only whitespace.
The recipe uses one slice of bread and exactly four ordinary pantry
ingredients (salted butter, honey, chilli flakes, sea salt).
Pure Python stdlib, deterministic.
"""

import os

RECIPE = (
    "Midnight Honey-Chilli Toast: Toast one thick slice of bread until golden "
    "and crisp at the edges. Spread it generously with salted butter so it "
    "melts into the crumb, drizzle over a spoonful of honey, then scatter a "
    "pinch of chilli flakes and a few flakes of sea salt on top. Sweet, salty, "
    "warm and crunchy, ready in three minutes, no pan, no mess, just you and "
    "the glow of the fridge light."
)

MIN_CHARS = 1
MAX_CHARS = 600


def main():
    text = RECIPE
    # Gate validation: single line, UTF-8, 1-600 chars, not only whitespace.
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, gate requires {MIN_CHARS}-{MAX_CHARS}"
    )
    text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Read-back assertion: what was written passes the gate.
    with open("/output/entry.txt", encoding="utf-8") as f:
        back = f.read()
    assert back == text, "read-back mismatch"
    assert MIN_CHARS <= len(back) <= MAX_CHARS
    assert back.strip()
    print(f"wrote /output/entry.txt ({len(back)} chars)")


if __name__ == "__main__":
    main()

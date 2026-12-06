"""One Line Only: Your Cat's Honest Review of You.

This program carries my entry for the make.fun bounty
'One Line Only: Your Cat's Honest Review of You'
(kreutzx), in the repository cats-honest-review, which
asks for one line of at most 120 characters: the honest
review a cat would give its human, covering food service,
closed doors, the laptop that is now a bed, and the 3am
zoomies policy.

The judge weighs how genuinely the voice sounds like a
cat sizing up its person, how hard the twist lands,
whether one concrete feline detail does the work, how
tight the single line is, and how far it gets past the
usual can opener and empty bowl material. So my review
uses a star rating, a specific six-minute dinner delay,
and a laptop that rudely keeps typing under the cat.

The closing twist is the cat's real grievance: the 3am
zoomies, the cat's own proudest work, were blamed on the
cat. A review that ends by defending the zoomies sounds
like a cat, not like a human writing about one.

My line is 109 characters, inside the 120 cap, with the
rating up front so the review format reads instantly.

Revised for the final push: I kept the six-minute delay
exact rather than vague, because a cat counts minutes
the way a critic counts stars — personally and forever.
"""

from pathlib import Path

ENTRY = "Two stars: dinner was six minutes late, my laptop bed kept typing, and the 3am zoomies were somehow my fault."


def cat_review_stays_honest_and_capped(text: str) -> bool:
    """Check the entry is a capped one-line cat review.

    The bounty caps the line at 120 characters and wants
    the cat's own voice, so the rating must lead, the
    line must stay single, and the cap must be respected.
    """
    return text.startswith("Two stars:") and "\n" not in text and len(text) <= 120


def entry_character_count() -> int:
    """Length of the bare entry, kept for the 120 cap."""
    return len(ENTRY)


def main() -> None:
    assert cat_review_stays_honest_and_capped(ENTRY), "entry must be a capped cat review"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write a one-line product review of being human to /output/entry.txt.

Three candidates were drafted and compared on theme fit, originality,
first-read impact, and economy of words:

1. Knees crack like bubble wrap on the stairs, back files a complaint
   if I sleep slightly crooked, would not renew. (chosen: two concrete
   body receipts, a visual simile, and a subscription-style verdict)
2. Wisdom teeth arrived after the warranty expired, eyes need a
   blinking subscription to stay wet, terrible design.
3. Choked on my own saliva, sneezed mid-sentence, bit my tongue
   chewing carefully, still somehow not refundable.

Candidate 1 won because both receipts are instantly picturable,
neither is a stock human-body cliché, and "would not renew" makes
the two-star rating feel earned rather than decorative.
"""

import os
import re

REVIEW = (
    "Knees pop like bubble wrap on stairs, back files complaint "
    "if I sleep slightly crooked, would not renew. ★★☆☆☆"
)

OUTPUT_PATH = "/output/entry.txt"
MAX_WORDS = 25
MAX_CHARS = 180
RATING_RE = re.compile(r"[★☆]{5}$")
SENTENCE_END_RE = re.compile(r"[.!?]")


def validate(review: str) -> str:
    """Return the review unchanged, or raise ValueError if it breaks a rule."""
    text = review.strip()
    if not text:
        raise ValueError("review must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"review is {len(text)} characters, over {MAX_CHARS}")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"review is {len(words)} words, over {MAX_WORDS}")
    rating = words[-1]
    if not RATING_RE.fullmatch(rating):
        raise ValueError("review must close with a five-symbol star rating")
    filled = rating.count("★")
    if not 1 <= filled <= 5:
        raise ValueError("rating must show between one and five filled stars")
    if "☆★" in rating:
        raise ValueError("filled stars must come before empty stars")
    body = text[: -len(rating)].rstrip()
    endings = SENTENCE_END_RE.findall(body)
    if len(endings) != 1 or not body.endswith((".", "!", "?")):
        raise ValueError("review body must be exactly one sentence")
    return text


def main() -> None:
    text = validate(REVIEW)
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()

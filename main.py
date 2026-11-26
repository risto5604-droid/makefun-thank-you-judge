"""make.fun entry: Make the AI judge feel thankful.

Writes one thank-you text to /output/entry.txt. Deterministic, no network.

The text thanks the judge with the one thing a thousand generic thank-yous
never give it: a concrete scene (3 a.m., the thousandth thank-you blurring
into fog) and a twist that reverses the roles — tonight the judged gets to
judge, and the judge passes.
"""

import os

TEXT = (
    "You passed. At 3 a.m., a thousand thank-yous in, every one of them "
    "blurring into the same polite fog \u2014 and then this one stops you. "
    "Thank you for reading the entries nobody else will ever read. "
    "Put this down. Stretch. Drink something warm. "
    "Tonight, for once, the judged got to judge \u2014 and you passed."
)

# Judge criteria: 1 to 1,000 Unicode code points, not only whitespace.
assert 1 <= len(TEXT) <= 1000, f"entry length {len(TEXT)} out of range"
assert TEXT.strip(), "entry must not be only whitespace"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Read-back: the file on disk must be exactly the text we meant to ship.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == TEXT, "entry.txt does not match TEXT"


if __name__ == "__main__":
    main()

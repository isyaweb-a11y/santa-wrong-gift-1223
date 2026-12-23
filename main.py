"""Santa's excuse for the wrong gift, delivered in person.

The joke: snow smudges the nice list, two names run together, and the
swap only becomes visible in one ridiculous image at the very end --
a cousin riding the kid's bike in a tutu. Santa opens cheerful and
flustered, owns the mistake, and the punch lands in the last word.
"""

import os

LINE = (
    "Ho ho ho \u2014 sorry, kiddo, snow smudged the nice list, your name "
    "ran into your cousin's, and he's now riding your bike in a tutu."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

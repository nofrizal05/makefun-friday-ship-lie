#!/usr/bin/env python3
"""The Friday Ship Lie-Off entry.

Writes one line (140 characters or fewer) to /output/entry.txt: the most
convincing lie a developer tells themselves right before shipping on a
Friday. Standard library only; no input, no network, deterministic.
"""

LINE = (
    "It's 4:58pm on a Friday, the tests are green \u2014 I'll merge now, "
    "production has never once punished optimism."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only white space"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

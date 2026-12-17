"""One line: the Wi-Fi router finally confesses.

Candidates considered while writing this entry:
- A smart fridge pinging 40,000 times a night to ask if they are
  still friends (absurd, but the fridge steals the scene).
- Refusing to stream a kiss rewound 14 times (specific grudge,
  but it reads as a complaint more than a confession).
- A secret arrangement with the microwave (the real-world source
  of 2.4 GHz interference, reframed as a conspiracy with a payoff).

The microwave arrangement won: it explains the nightly death, it
is specific to a router's actual life, and the deadpan payoff --
blame the ISP, both appliances get the night off -- lands in one
breath. Deterministic, standard library only, no input read.
"""

import os

# Final wording: "mid-movie" names the worst moment up front,
# the colon sets up the three-beat arrangement, and the last
# clause is the deadpan payoff. One sentence, 135 characters.
LINE = (
    "I die mid-movie because the microwave and I have an "
    "arrangement: it screams, I faint, you blame the ISP, "
    "and we both get the night off."
)


def main() -> None:
    """Write the single confession line to /output/entry.txt."""
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

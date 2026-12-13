"""Write a one-line Yelp review from a game character about their player."""

from pathlib import Path

LINE = (
    "★☆☆☆☆ You named me Sir Fartsalot, then made kings, priests, and my "
    "dying mother say it with full ceremony. I am a knight, not your "
    "group-chat joke."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

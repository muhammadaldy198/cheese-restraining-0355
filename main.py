from pathlib import Path

# The fridge as family-group-chat snitch: fourth 2 AM opening,
# and the contents have started organising against the visitor.
LINE = (
    "Fourth visit tonight. The cheese just texted the family group chat: "
    "he is back, hide the good leftovers, lock the door."
)


def main() -> None:
    if not 1 <= len(LINE) <= 180:
        raise ValueError("line must be 1 to 180 characters")
    if LINE != LINE.strip() or "\n" in LINE or "\t" in LINE:
        raise ValueError("line must be one trimmed line")
    if "Fourth" not in LINE:
        raise ValueError("the fourth opening is the joke")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

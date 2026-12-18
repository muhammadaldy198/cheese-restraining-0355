from pathlib import Path

# One sentence only, in the fridge's own voice to the family chat:
# fourth 2 AM opening, socks in the fridge light, cheesecake punchline.
LINE = (
    "2:07 AM, fourth opening: he took nothing, just stood in my light "
    "in his socks and told the cheesecake, 'Don't wait up.'"
)


def main() -> None:
    if not 1 <= len(LINE) <= 180:
        raise ValueError("line must be 1 to 180 characters")
    if LINE != LINE.strip() or "\n" in LINE or "\t" in LINE:
        raise ValueError("line must be one trimmed line")
    if "fourth opening" not in LINE or "2:07 AM" not in LINE:
        raise ValueError("fourth opening at 2 AM is the joke")
    if LINE.count(".") != 1 or not LINE.endswith(".'"):
        raise ValueError("exactly one sentence, punchline last")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

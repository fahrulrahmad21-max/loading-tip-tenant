"""Write one loading-screen tip for surviving everyday adult life."""

OPENING = "Tip: fold laundry straight from the dryer"
ESCALATION = "or it becomes a chair, a wardrobe,"
PUNCHLINE = "and eventually a second tenant who pays no rent."

LINE = f"{OPENING} {ESCALATION} {PUNCHLINE}"


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

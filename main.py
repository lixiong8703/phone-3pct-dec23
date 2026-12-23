"""One line from a phone at 3%: a specific 1:12 a.m. text, death as rescue."""
from pathlib import Path

LINE = "3%: I'm dying right before you answer your ex's 1:12 a.m. 'u up?' — consider it my final act of love."


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    # Gate + premise guard: 3% phone, named person/moment, back-half punchline.
    for required in ("3%:", "your ex's 1:12 a.m. 'u up?'", "final act of love"):
        assert required in LINE, required
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

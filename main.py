"""One text message from a 5 a.m. alarm clock, ending in a period."""

from pathlib import Path

LIMIT = 140
LINE = (
    "It's 5 a.m. You set me last night with the confidence of a "
    "person who had never met you."
)


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT and LINE.endswith(".")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

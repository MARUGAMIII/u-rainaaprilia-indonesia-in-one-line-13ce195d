"""Indonesia in One Line: write the entry line to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Fly to Flores, Indonesia: a Komodo dragon crosses your trail before "
    "breakfast, you snorkel over coral off Pink Beach by noon, and fruit "
    "bats pour overhead at dusk as fish sizzles with lime and chilli and "
    "the crew refuses to let your plate stay empty."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="ascii")


if __name__ == "__main__":
    main()

"""The lie told at 6:48, written to /output/entry.txt."""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

SENTENCE = (
    "At 6:48 I promise myself a four-minute shower, a real breakfast "
    "and a reply to my sister before work — knowing the rice wins "
    "and she gets a voice note at midnight."
)


LIMIT = 240


def check(text: str) -> str:
    if "\n" in text or text != text.strip() or "  " in text:
        raise ValueError("one tidy line only")
    if sum(text.count(m) for m in ".!?") != 1:
        raise ValueError("one sentence, no more")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} characters; limit is {LIMIT}")
    return text


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(check(SENTENCE), encoding="utf-8")
    OUTPUT.chmod(0o644)


if __name__ == "__main__":
    main()

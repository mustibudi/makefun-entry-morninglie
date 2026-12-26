"""The lie told at 10:47, written to /output/entry.txt."""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

SENTENCE = (
    "Every night at 10:47 I set a 5:30 alarm and lay out my running "
    "shoes, sincerely believing tomorrow-me will use them \u2014 three "
    "weeks on, they still have the tags on."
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

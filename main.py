"""Morning lie entry.

Writes one sentence (at most 240 characters) to /output/entry.txt:
the small lie told to oneself each morning to get through the day.
"""

from pathlib import Path

MAX_LENGTH = 240
OUTPUT = Path("/output/entry.txt")

ENTRY = (
    "After the third snooze I promise myself I'll shower in four minutes, "
    "eat something that isn't last night's rice, and finally reply to my "
    "sister, even though we both know the rice is breakfast and she'll get "
    "a voice note at midnight."
)


def check(text: str) -> str:
    """Return text unchanged if it fits the rules, else raise."""
    if not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip() or "  " in text:
        raise ValueError("entry must not have stray spaces")
    endings = sum(text.count(mark) for mark in ".!?")
    if endings != 1 or text[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(text)} characters; limit is {MAX_LENGTH}"
        )
    return text


def main() -> None:
    """Check the sentence, then write it to the output file."""
    sentence = check(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(sentence, encoding="utf-8")
    OUTPUT.chmod(0o644)


if __name__ == "__main__":
    main()

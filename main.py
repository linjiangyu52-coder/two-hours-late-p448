"""Write one excuse text for a boss after waking up two hours late.

The message is a single flustered text: a nine-minute snooze that the
sleeper's body somehow filed as a two-hour sabbatical. It stays well
inside the competition limits (at most 25 words, at most 180 chars).
"""

import os

MAX_WORDS = 25
MAX_CHARS = 180

MESSAGE = (
    "Sorry, boss \u2014 I hit snooze for nine minutes and my body filed it "
    "as a two-hour sabbatical. Logging on now, mortified."
)


def check(message: str) -> str:
    """Return the message unchanged, or raise if it breaks the limits."""
    words = message.split()
    if not message.strip():
        raise ValueError("message must not be blank")
    if len(words) > MAX_WORDS:
        raise ValueError(f"message has {len(words)} words, limit is {MAX_WORDS}")
    if len(message) > MAX_CHARS:
        raise ValueError(f"message has {len(message)} chars, limit is {MAX_CHARS}")
    return message


def main() -> None:
    text = check(MESSAGE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(text)
    print(f"({len(text.split())} words, {len(text)} characters)")


if __name__ == "__main__":
    main()

"""Santa explains the delay; the cookies handle diplomacy."""

import pathlib

ENTRY = "Sorry I'm late — your chimney had a 'no solicitors' sign, so I had to circle the block until your cookies negotiated my entry."
MAX_CHARS = 140


def santa_says():
    apology = ENTRY.strip()
    assert len(apology) <= MAX_CHARS, "Santa rambled past the limit"
    assert apology, "Santa arrived with nothing to say"
    return apology


def deliver(text):
    target_dir = pathlib.Path("/output")
    try:
        target_dir.mkdir(exist_ok=True)
        target = target_dir / "entry.txt"
    except OSError:
        target = pathlib.Path("entry.txt")
    target.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    # Route approved after cookie-based negotiations.
    deliver(santa_says())

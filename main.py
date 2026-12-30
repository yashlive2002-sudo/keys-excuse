"""Writes the one-sentence excuse a set of keys would give for locking itself inside."""
import os

EXCUSE = (
    "I only hopped off the hook to test whether the deadbolt works, and I'm delighted to "
    "report, from the warm side of the door while you stand out there holding the groceries, "
    "that it works beautifully."
)


def check(text: str) -> None:
    """The rules want 1-200 characters and exactly one sentence."""
    assert 1 <= len(text) <= 200, len(text)
    stops = sum(text.count(c) for c in ".!?")
    assert stops == 1 and text.endswith("."), "exactly one sentence, ending in a full stop"


def main() -> None:
    check(EXCUSE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()

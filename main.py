"""Writes the one-sentence excuse a set of keys would give for locking itself inside."""
import os

EXCUSE = (
    "I only jumped off the hook to test whether the deadbolt works, and I'm pleased to "
    "report, from the warm side of the door while you stand out there in the rain, that it works beautifully."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()

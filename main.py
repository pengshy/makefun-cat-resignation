from pathlib import Path

ENTRY = (
    "I resign from being your roommate, alarm clock, and therapist, "
    "effective immediately, though I retain full rights to your pillow, "
    "chair, and warm laundry."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

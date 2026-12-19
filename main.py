"""Family First: the last cookie, reunited."""
import os

TEXT = (
    "The last cookie looked lonely, so I reunited it with the "
    "other eleven. In my stomach. Family first."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT.strip() + "\n")


if __name__ == "__main__":
    main()

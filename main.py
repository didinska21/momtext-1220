"""Write the one-line entry to /output/entry.txt."""
import os

ENTRY = 'honey how do i delete the photo of my thumb i sent to the whole family. also you look thin. eat. love mom'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

"""Write the one-line popup entry to /output/entry.txt."""
import os

LINE = "Restart required to install updates: we moved one button, so your 40 unsaved tabs must die now."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

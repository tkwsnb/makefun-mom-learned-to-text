from pathlib import Path

OPENING = "HI HONEY THIS IS MOM. WHY IS EVERYTHING YELLING."
SIGN_OFF = "ALSO THE DUCK SAYS I LOVE YOU. CALL ME ON THE PHONE PHONE"
OUTPUT_PATH = Path("/output/entry.txt")


def build_entry_text() -> str:
    return " ".join((OPENING, SIGN_OFF))


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(build_entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()

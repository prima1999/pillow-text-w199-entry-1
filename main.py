from pathlib import Path

OPENING = "I'm rooting for her now:"
REASON = "she fluffed me once,"
GRIEVANCE = "and you've drooled on me for years."
TEXT = " ".join([OPENING, REASON, GRIEVANCE])


def write_entry():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()

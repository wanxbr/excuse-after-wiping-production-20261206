from pathlib import Path


ENTRY = b"Wait, that was staging. ...Why is the CEO already in the channel?\n"


if __name__ == "__main__":
    output_file = Path("/output/entry.txt")
    output_file.parent.mkdir(parents=True, exist_ok=True)
    output_file.write_bytes(ENTRY)

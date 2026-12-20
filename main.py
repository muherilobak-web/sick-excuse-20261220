import os

EXCUSE = "Sorry, I'm calling in sick — my toddler coughed straight into my mouth at 3 a.m., and my immune system has filed for divorce."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as entry_file:
        entry_file.write(EXCUSE)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()

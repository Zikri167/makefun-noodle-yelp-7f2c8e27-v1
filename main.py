import os

LINE = (
    "Four stars for the fork on my lid at 2:03 a.m.: you kept one small "
    "promise for three minutes, which tonight counts as character growth."
)


def main():
    assert 1 <= len(LINE) <= 199
    assert LINE.strip()
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

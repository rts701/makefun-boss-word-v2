import os


ENTRY = "Relentless"

# The gate requires 1-30 characters, not only whitespace.
assert 1 <= len(ENTRY) <= 30, "entry must be 1-30 characters"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

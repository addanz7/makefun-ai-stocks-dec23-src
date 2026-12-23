import os

ENTRY = "AI stocks win the next year: their earnings compound quarterly, while Bitcoin only compounds arguments about what it's for."


def main():
    assert ENTRY.strip() and "\n" not in ENTRY and len(ENTRY) + 1 <= 180
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

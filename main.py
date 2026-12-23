import os

ENTRY = "Archaeological. My router sends packets by carrier pigeon."


def main():
    assert len(ENTRY) <= 180, f"ENTRY too long: {len(ENTRY)} > 180"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

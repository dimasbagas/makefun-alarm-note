import os

LINE = ("Please excuse him: I rang at 7, he snoozed me nine times, and at "
        "some point a clock has to respect that level of commitment.")


def main():
    # Gate: /output/entry.txt must be 1-200 characters of UTF-8 text.
    assert 1 <= len(LINE) <= 200, len(LINE)
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

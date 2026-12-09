import os

LINE = (
    "In a silent boardroom, twelve executives watching, I shook the CEO's "
    'hand and said: "Sorry, your fly\'s down."'
)
assert 1 <= len(LINE) <= 140


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

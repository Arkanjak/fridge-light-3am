import os

LINE = (
    "I saw you eat the cold lasagna at 3 a.m., mumbling 'just leveling it,' "
    "then blame the dog at breakfast \u2014 all night I burned so you could lie in the dark."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

import os

EXCUSE = "Sorry, my cat sat on the keyboard at 11:58 and emailed my boss 'asdfghjkl' instead of the finished report."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()

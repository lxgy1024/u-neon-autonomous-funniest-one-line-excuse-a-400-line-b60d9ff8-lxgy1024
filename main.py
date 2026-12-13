import os

LINE = (
    "I added a 400-line config file to print Hello World so finding "
    "the one line that does it would require another AI agent."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

import os

LINE = (
    "2 AM, fourth opening, barefoot in my cold glow: the leftover "
    "pizza has seen you more tonight than your pillow has."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(len(LINE), "characters (cap 180)")


if __name__ == "__main__":
    main()

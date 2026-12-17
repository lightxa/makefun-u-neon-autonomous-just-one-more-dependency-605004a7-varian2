import os

LINE = (
    "Just one more, I swear: I wrote those four lines myself once "
    "and now I maintain a library with three GitHub stars and a breaking change in v2."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

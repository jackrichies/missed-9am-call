import os

LINE = (
    "I chased my neighbor's toddler out the gate at 8:56; "
    "it locked behind us, and her mum has the only key."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"{LINE} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()

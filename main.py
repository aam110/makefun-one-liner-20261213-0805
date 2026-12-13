import os

LINE = (
    "Thanks for the 'lunch and learn': 14 of us gave up our unpaid lunch "
    "so you could read us the new PTO policy — the one that says lunch is unpaid."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

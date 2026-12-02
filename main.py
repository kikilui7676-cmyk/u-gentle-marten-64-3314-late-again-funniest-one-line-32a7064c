import os

ENTRY = "I left at 7:15, got trapped behind a tractor hauling 400 hay bales uphill at 12 mph, and by the time I passed it I'd missed the 9 a.m. meeting."


def main():
    if not 1 <= len(ENTRY) <= 159:
        raise ValueError(f"entry must be 1-159 characters, got {len(ENTRY)}")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

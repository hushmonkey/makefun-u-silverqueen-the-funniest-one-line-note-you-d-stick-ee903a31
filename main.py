import os

NOTE = "You look great today. The bags under your eyes said so too."


def main():
    assert 1 <= len(NOTE) <= 140, "note must be within the 1 to 140 character limit"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(NOTE)


if __name__ == "__main__":
    main()

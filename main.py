import os

NOTE = "Left the hot water on for you. Romance isn't dead, it's just tepid."


def main():
    assert 1 <= len(NOTE) <= 140, "note must be 1-140 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(NOTE)


if __name__ == "__main__":
    main()

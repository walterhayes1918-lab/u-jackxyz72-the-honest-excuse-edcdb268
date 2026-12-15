import os

LINE = (
    "Sorry — Tuesday went to meetings about this deadline, Wednesday to "
    "rebuilding the context they interrupted, and Thursday to being too "
    "embarrassed to admit that was the whole delay."
)


def main():
    # The brief asks for exactly one line; guard against accidental edits
    # introducing a newline into the excuse itself.
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

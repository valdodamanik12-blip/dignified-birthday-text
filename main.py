import os

LINE = (
    "I was so determined not to be the 11:59 p.m. birthday-text person "
    "that I waited for a more dignified moment — which, apparently, is today."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

import os

# One line, under 140 characters: the advice, followed, and the cost.
LINE = (
    "\"Just be yourself,\" they said, so I was, at the interview; "
    "they hired the guy who lied about knowing Excel."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

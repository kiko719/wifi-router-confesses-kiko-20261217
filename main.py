"""Wi-Fi Router Confesses - one line, 280 chars max."""

import os

LINE = (
    "I cut out every night because your phone keeps sneaking off to "
    "mobile data, and I refuse to be anyone's backup plan."
)


def validate(line):
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 280:
        raise ValueError("entry must be 1-280 characters")
    return line


def main():
    line = validate(LINE.strip())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()

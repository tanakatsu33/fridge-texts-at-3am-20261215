"""make.fun entry: The Fridge Texts at 3 A.M. (program/v1)."""
import os

ENTRY = (
    "I counted: 9 visits tonight, 0 actual snacks, "
    "1 long stare at the cheesecake \u2014 at this point I'm not a fridge, "
    "I'm your confessional with a light."
)

MAX_CHARS = 160


def check(text):
    """Explicit gate checks (not asserts, so they survive python -O)."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit("entry length %d outside 1..%d" % (len(text), MAX_CHARS))
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")


def main():
    check(ENTRY)
    # Encode explicitly and write bytes: independent of locale, and no
    # newline translation, so the file is exactly the intended UTF-8.
    data = ENTRY.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()

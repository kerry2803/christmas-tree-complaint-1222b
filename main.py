import os

ENTRY = "I've held 43 ornaments, 300 lights and your crooked star since December 1st, and I watched Dad shake his own present twice—refill my bowl, or Mom hears who 'fixed' the tape."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY and 1 <= len(written) <= 200 and "\n" not in written


if __name__ == "__main__":
    main()

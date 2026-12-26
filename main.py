import os

ENTRY = (
    "For the fourth morning running I swear at 6:47 that tonight ends "
    "at ten, then at 11:58 I'm eating cold rice over the sink in "
    "yesterday's shirt, telling tomorrow-me he can afford to be tired."
)


def main():
    assert 1 <= len(ENTRY) <= 240, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

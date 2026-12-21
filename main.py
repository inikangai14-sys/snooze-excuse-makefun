import os

ENTRY = "Five more minutes, please — I'm still legally a croissant until my consciousness finishes preheating."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY and "\r" not in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "wb") as f:
        f.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()

import os

ENTRY = (
    "Two stars: the room is a freezing crater with no roof, "
    "the wine list is one bottle of recycled water, "
    "and the view of Earth is so good I paid the $90,000 bill twice."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()




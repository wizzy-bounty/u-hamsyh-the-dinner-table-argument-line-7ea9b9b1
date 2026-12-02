import os

ENTRY = "Mashed potatoes need lumps, because smooth mash is baby food wearing a dinner jacket."


def resolve_output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry():
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()

import os

# One funny line, spoken by the pillow in its own defence (gate: <=160 chars).
ENTRY = (
    "I only held his head still, Your Honour — he did all the "
    "drooling, snoring, and 3 a.m. confessing himself."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

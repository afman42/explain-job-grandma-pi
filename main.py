import os

TEXT = (
    "Grandma, I'm a cloud engineer: I store everyone's photos in a sky cupboard "
    "and sprint with buckets whenever it starts raining inside."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)

with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)

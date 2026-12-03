import os

LINE = "Buffed gravity: your phone now lands screen-down 100% of the time."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod(path, 0o644)

assert 1 <= len(LINE) <= 180, "line outside 1-180 gate"

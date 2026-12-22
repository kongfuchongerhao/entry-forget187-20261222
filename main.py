# One-line excuse for forgetting to reply (make.fun entry).
import os

LINE = (
    "Sorry — I read your text in the shower, composed a perfect reply "
    "in my head, and my brain filed it under 'sent' with total confidence."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)

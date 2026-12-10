import os
# Your Mom's Most Repeated Line — one-line entry, 73 chars.
# Gate: /output/entry.txt must be UTF-8, 1-200 chars, not only whitespace.
LINE = "I said take the chicken out at noon, not at 5:47 when everybody's hungry."
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)

import os

LINE = "Second Sock Amnesty: wear the odd sock you've kept 11 months, leave its mate's drawer open, and declare the dryer innocent by lunch."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)

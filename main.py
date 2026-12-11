import os

TEXT = "The robots didn't seize power; my vacuum just started leaving passive-aggressive maps of where I drop crumbs, and now I apologise to it before guests arrive."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)

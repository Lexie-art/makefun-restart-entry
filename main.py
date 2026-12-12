import os
line = "Restart required to install updates: we moved one button, so your 40 unsaved tabs must die now."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)

import os

LINE = "Mochi, my grey cat with one torn ear, drops a single sock on my face at 3 a.m. every night, then sits on my chest until I admit she is in charge."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

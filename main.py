import os

LINE = "He knows my name, forgets my water, and calls my droop dramatic: loved daily, hydrated eventually—five stars for devotion, two for rain."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

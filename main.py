import os

TEXT = "My Wi-Fi has full bars and zero shame — it streams 4K for the neighbours and buffers for me, the person paying for it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)

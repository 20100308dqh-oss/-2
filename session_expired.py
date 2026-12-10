import os
line = "Your session has expired — not three minutes ago, but the second you finished, satisfied, thinking this time it worked. We saved nothing."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)

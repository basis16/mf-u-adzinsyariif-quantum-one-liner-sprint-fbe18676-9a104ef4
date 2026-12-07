import os

os.makedirs("/output", exist_ok=True)
line = "Before you read this, I was hilarious; now that you've observed me, I'm merely probable."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)

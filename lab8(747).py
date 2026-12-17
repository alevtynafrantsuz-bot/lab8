import random

with open("input.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

print(random.choice(lines).strip())

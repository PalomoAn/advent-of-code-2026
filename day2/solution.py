import sys
from pathlib import Path
from collections import Counter

HERE = Path(__file__).parent
COLORS = "roygbv"
current1 = 0
total1 = 0

path = HERE / (sys.argv[1] if len(sys.argv) > 1 else "input.txt")

with open (path) as f:
      program = f.read().strip()

def distance(target, current):
    d = (target - current) % 6
    if d == 0:
        d = 6
    return d

for ch in program:
    target1 = COLORS.index(ch)
    total1 += distance(target1, current1)
    current1 = target1
print(total1)

bag = Counter(program)
current = 0
total = 0

for _ in range(len(program)):
    best = None
    best_dist =0

    for color in bag:
        if bag [color] > 0:
            dist = distance(COLORS.index(color), current)
            if dist > best_dist:
                best = color
                best_dist = dist
    total += best_dist
    assert best is not None    
    bag[best] -= 1
    current = COLORS.index(best)
print(total)
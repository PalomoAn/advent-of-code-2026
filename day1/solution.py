from collections import Counter
from math import prod
import sys

def solve(path):
    with open(path) as f:
        ids = [int(line) for line in f.read().split()]
    counts = Counter(ids).most_common()

    part1 = prod(id_ for id_, count in counts[:3])
    part2 = prod(id_ for id_, count in counts[-3:])
    return part1, part2

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    part1, part2 = solve(path)
    print("Part 1:", part1)
    print("Part 2:", part2)
from collections import Counter
from math import prod

def part1(path):
    with open(path) as f:
        lines = f.read().splitlines()

    counts = Counter(lines)
    top3 = counts.most_common(3)
    total = prod(int(num) for num, _ in top3)
    return total

def part2(path):
    with open(path) as f:
        lines = f.read().splitlines()
    
    counts = Counter(lines)
    least3 = counts.most_common()[-3:]
    total = prod(int(num) for num, _ in least3)
    return total

if __name__ == "__main__":
    print(part1("inputs/day1.txt"))
    print(part2("inputs/day1.txt"))

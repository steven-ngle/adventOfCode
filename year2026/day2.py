def part1(path):
    with open(path) as f:
        line = f.read().strip()

    colors = "roygbv"
    distance = 0
    position = 0

    for l in line:
       target = colors.index(l)

       position = (position + 1) % 6
       distance = distance + 1
       
       while position != target:
           position = (position + 1) % 6
           distance = distance + 1

    return distance

if __name__ == "__main__":
    print(part1("inputs/day2.txt"))
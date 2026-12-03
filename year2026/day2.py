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

def part2(path):
    with open(path) as f:
        line = f.read().strip()
    
    counter = {}
    for l in line:
        counter[l] = counter.get(l, 0) + 1

    colors = "roygbv"
    distance = 0
    position = 0 

    while sum(counter.values()) > 0:
        color = colors[position]
        while counter.get(color, 0) > 0:
            distance = distance + 6
            counter[color] = counter.get(color, 0) - 1

        if sum(counter.values()) == 0:
            break
        
        back = 1
        col = (position - back) % 6
        while counter.get(colors[col], 0) == 0:
            back = back + 1
            col = (position - back) % 6

        distance = distance + 6 - back
        position = col
        counter[colors[col]] = counter.get(colors[col], 0) - 1

    return distance

if __name__ == "__main__":
    print(part1("inputs/day2.txt"))
    print(part2("inputs/day2.txt"))
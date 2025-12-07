# keys are (starting index, number of available digits)


def parse_range(line):
    start, end = (int(x) for x in line.split("-"))
    return start, end


def in_any_range(ranges, value):
    for rmin, rmax in ranges:
        if value >= rmin and value <= rmax:
            return True
    return False

def main(filename):
    ranges = []
    parse_ranges = True
    count = -1
    with open(filename, "r") as f:
        for line in f.readlines():
            line = line.strip()
            if line == "":
                parse_ranges = False
                break
            
            if parse_ranges:
                ranges.append(parse_range(line))
            else:
                if in_any_range(ranges, int(line)):
                    count += 1
    sorted_ranges = sorted(ranges, key=lambda range: range[0])
    print(sorted_ranges)

    current_end = 0
    current_value = 0

    for range_start, range_end in sorted_ranges:
        if range_start > current_end:
            count += (current_end - current_value + 1)
            print(f"Adding from {current_value} to {current_end}")
            current_value = range_start
            current_end = range_end
        elif range_end > current_end:
            current_end = range_end
    
    count += (current_end - current_value + 1)
    print(f"Adding from {current_value} to {current_end}")
    print(count)

            

if __name__ == "__main__":
    main("input.txt")
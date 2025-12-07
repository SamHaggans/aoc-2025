def is_matching(str):

    strlen = len(str)
    for length in range(1, strlen//2 + 1):
        if strlen % length:
            continue
        if str[:length] * (strlen // length) == str:
            return True
    return False

def get_range_range(range_str):
    first, second = (int(st) for st in range_str.split("-"))
    return range(first, second + 1)

def main(filename):
    sum = 0
    with open(filename, "r") as f:
        for line in f.readlines():
            for rng in line.split(","):
                rngg = get_range_range(rng)
                for val in rngg:
                    if is_matching(str(val)):
                        print(f"Invalid is {val}")
                        sum += val
    print(sum)

            

if __name__ == "__main__":
    main("input.txt")
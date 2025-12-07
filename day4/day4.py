# keys are (starting index, number of available digits)


def get_surrounding_count(row, col, grid):
    options = ((-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1))
    count = 0
    for opt in options:
        try_row = row + opt[0]
        try_col = col + opt[1]

        if try_row < 0 or try_row >= len(grid) or try_col < 0 or try_col >= len(grid[0]):
            continue
        if grid[try_row][try_col] == "@":
            count += 1
    return count

def count_valid_rolls(grid):
    valid_removals = []
    for rc, row in enumerate(grid):
        for cc, item in enumerate(row):
            print(f"Checking {item} at {rc},{cc}")
            if item == "@" and get_surrounding_count(rc, cc, grid) < 4:
                valid_removals.append((rc, cc))
    return valid_removals



def main(filename):
    count = 0
    grid = []
    with open(filename, "r") as f:
        for line in f.readlines():
            line = line.strip()
            line_grid = []
            for char in line:
                line_grid.append(char)
            grid.append(line_grid)
    while True:
        valid_removals = count_valid_rolls(grid)

        count += len(valid_removals)
        if len(valid_removals) == 0:
            break
        for remr, remc in valid_removals:
            grid[remr][remc] = "."

    print(count)

            

if __name__ == "__main__":
    main("input.txt")
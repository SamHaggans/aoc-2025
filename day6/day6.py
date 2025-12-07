# keys are (starting index, number of available digits)


def parse_range(line):
    start, end = (int(x) for x in line.split("-"))
    return start, end


def in_any_range(ranges, value):
    for rmin, rmax in ranges:
        if value >= rmin and value <= rmax:
            return True
    return False

def transpose(arr):
    width = len(arr[0])
    height = len(arr)
    new_arr = []
    for _ in range(width):
        new_arr.append([""] * height)
    for rc, row in enumerate(arr):
        for cc, val in enumerate(row):
            new_arr[cc][rc] = val
    return new_arr


def main(filename):
    solutions = []
    numbers = []
    line_values = []
    input_array = []
    with open(filename, "r") as f:
        for row, line in enumerate(f.readlines()):
            line = line.replace("\n", "").replace("\r", "")
            line_values = [char for char in line]
            input_array.append(line_values)


    solutions = []
    transposed = transpose(input_array)
    current_operator = ""
    current_operands = []
    expect_next_to_be_operator = True
    anscount = 0
    print(transposed)
    for line in transposed:
        if expect_next_to_be_operator:
            current_operator = line[-1]
            print(f"Found op {current_operator}")
            line[-1] = ""
            expect_next_to_be_operator = False
        print(line)
        current_operand = "".join(line)
        if current_operand.strip() == "":
            if current_operator == "+":
                solutions.append(0)
                for num in current_operands:
                    solutions[anscount] += num
                anscount += 1
            elif current_operator == "*":
                solutions.append(1)
                for num in current_operands:
                    solutions[anscount] *= num
                anscount += 1
            expect_next_to_be_operator = True
            current_operands = []
        else:
            print(f"Adding {current_operand}")
            current_operands.append(int(current_operand))
    print(solutions)
    print(sum(solutions))
            


            

if __name__ == "__main__":
    main("input.txt")
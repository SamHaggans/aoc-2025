# keys are (starting index, number of available digits)


def get_best(inp, start_index, available_digits, memoization_table):
    if (start_index, available_digits) in memoization_table:
        return memoization_table[(start_index, available_digits)]
    if (len(inp) - start_index < available_digits) or available_digits == 0:
        memoization_table[(start_index, available_digits)] = 0
        return 0
    else:
        next_best = get_best(inp, start_index + 1, available_digits, memoization_table)

    this_best = int(inp[start_index]) * (10**(available_digits - 1)) + get_best(inp, start_index + 1, available_digits - 1, memoization_table)

    solution = max(this_best, next_best)

    memoization_table[(start_index, available_digits)] = solution

    return solution


def get_first_max_index(inp):
    max_index = 0
    max_val = 0
    for i, char in enumerate(inp):
        if int(char) > max_val:
            max_index = i
            max_val = int(char)
    return max_index, max_val



def main(filename):
    sum = 0
    with open(filename, "r") as f:
        for line in f.readlines():
            line = line.strip()
            memoization_table: dict[tuple[int, int], int] = {}
            #max_index, max_value = get_first_max_index(line[:len(line)-1])
            #second_digit_max_index, second_digit_value = get_first_max_index(line[max_index+1:])
            solution = get_best(line, 0, 12, memoization_table)
            print(f"Using {solution}")
            sum += solution
    print(sum)

            

if __name__ == "__main__":
    main("input.txt")
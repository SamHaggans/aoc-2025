

def get_splitter_indices(line):
    ans = set()
    for i, char in enumerate(line):
        if char == "^":
            ans.add(i)
    return ans


def get_sub_counts(lines, line_index, current_position_index, table):
    if line_index == len(lines):
        return 1
    if (line_index, current_position_index) in table:
        return table[(line_index, current_position_index)]

    split_indices = get_splitter_indices(lines[line_index])
    if current_position_index in split_indices:
        ans = get_sub_counts(lines, line_index + 1, current_position_index - 1, table) + get_sub_counts(lines, line_index + 1, current_position_index + 1, table)
        table[(line_index, current_position_index)] = ans
        return ans
    else:
        ans = get_sub_counts(lines, line_index + 1, current_position_index, table)
        table[(line_index, current_position_index)] = ans
        return ans


def main(filename):
    # table -> maps ()
    lines = []
    splits = 0
    table = {}
    current_positions = set()
    new_posns = set()
    with open(filename, "r") as f:
        lines = [l.strip() for l in f.readlines()]
    
    current_positions.add(lines[0].index("S"))

    splits = get_sub_counts(lines, 1, lines[0].index("S"), table)
    print(splits)
                
            
            


            

if __name__ == "__main__":
    main("input.txt")
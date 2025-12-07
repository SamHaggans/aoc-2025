def modify_current(value, nxt: str):
    start_value = value
    delta: int
    if nxt[0] == "L":
        delta = -1 * int(nxt.strip()[1:])
    else:
        
        delta = int(nxt.strip()[1:])
    

    # if value < 0:
    #     value = 99 - value
    count = 0
    if abs(delta) > 99:
        print(f"Count incrementing {abs(delta) // 100}")
        count = abs(delta) // 100
    print(f"Delta is {delta}")
    if delta < 0:
        delta = delta % 100
        if delta != 0:
            delta = delta - 100
    else:
        
        delta = delta % 100
    print(f"Corrected delta is {delta}")

    value += delta
    start_val = value
    value = value % 100

    if value != start_val and value != 0 and start_value != 0:
        print(f"Count incrementing by one: {start_val} and {value}")
        count += 1
    return (value, count)

def main(filename):
    with open(filename, "r") as f:
        ans = 0
        current = 50
        for line in f.readlines():
            current, tmp_ans = modify_current(current, line)
            ans += tmp_ans
            print(f"Current is now {current, tmp_ans}")
            if current == 0:
                ans += 1
    print(ans)

if __name__ == "__main__":
    main("input_test.txt")
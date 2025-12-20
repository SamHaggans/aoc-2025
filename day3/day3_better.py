from pathlib import Path
from typing import Iterable


def max_subsequence_value(seq: str, length: int) -> int:
    """
    Return the largest possible value that can be formed by choosing exactly
    `length` digits from `seq` while preserving their order.
    Uses a monotonic stack to build the lexicographically largest subsequence.
    """
    if length <= 0:
        return 0
    if length > len(seq):
        # If the input is shorter than requested, just use everything available.
        length = len(seq)

    stack: list[str] = []
    to_drop = len(seq) - length

    for ch in seq:
        while to_drop and stack and stack[-1] < ch:
            stack.pop()
            to_drop -= 1
        stack.append(ch)

    # Stack can be longer if we never exhausted drops; trim to the desired size.
    chosen = stack[:length]
    return int("".join(chosen)) if chosen else 0


def solve(lines: Iterable[str], length: int) -> int:
    return sum(max_subsequence_value(line.strip(), length) for line in lines if line.strip())


def main(filename: str | None = None) -> None:
    base_dir = Path(__file__).resolve().parent
    target = base_dir / "input.txt" if filename is None else Path(filename)
    lines = target.read_text().splitlines()
    part1 = solve(lines, 2)
    part2 = solve(lines, 12)

    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")


if __name__ == "__main__":
    main()

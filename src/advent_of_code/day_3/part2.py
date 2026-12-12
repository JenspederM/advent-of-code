from collections import OrderedDict
from pathlib import Path

from advent_of_code.shared import IVec2


def parse(input_txt: str) -> OrderedDict[IVec2, bool]:
    input_lines = input_txt.splitlines()
    positions = OrderedDict()
    for y, line in enumerate(input_lines):
        for x, symbol in enumerate(line):
            if symbol != "#":
                continue
            positions[IVec2(x, y)] = True
    return positions


def solve(input_txt: str):
    positions = parse(input_txt)
    n_squares = 0
    for current in positions:
        candidates = {v for v in positions if v != current}
        for candidate in candidates:
            diff = candidate - current
            corner_1 = IVec2(current.x + diff.y, current.y - diff.x)
            corner_2 = IVec2(candidate.x + diff.y, candidate.y - diff.x)
            if corner_1 in candidates and corner_2 in candidates:
                n_squares += 1

    return str(n_squares // 4)


if __name__ == "__main__":
    tests = [
        (
            """#...#
.....
.....
.....
#...#""",
            "1",
        ),
        (
            """.#...
....#
.....
#....
...#.""",
            "1",
        ),
        (
            """..#..
.....
#...#
.....
..#..""",
            "1",
        ),
        (
            """....#..
.......
#......
.......
......#
.......
..#....""",
            "1",
        ),
        (
            """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""",
            "6",
        ),
        (
            """..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""",
            "6",
        ),
        (
            """#.###
.##.#
##.##
.#.#.
.##.#""",
            "5",
        ),
        (
            """#######
#######
#######
#######
#######
#######
#######""",
            "196",
        ),
    ]

    for i, (test, expected) in enumerate(tests):
        print(f"Running {i + 1}/{len(tests)}: ", end=" ")
        result = solve(test)
        assert result == expected, f"{result} != {expected}\n---\n{test}"
        print("OK")

    input_file = Path(__file__).parent / "input.txt"
    if input_file.exists():
        input_txt = input_file.read_text().strip()
        if not input_txt:
            raise RuntimeError("Something is wrong with the input")
        print(solve(input_txt))

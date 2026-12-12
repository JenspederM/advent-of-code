from pathlib import Path

from advent_of_code.shared import IVec2


def parse(input_txt: str) -> set[IVec2]:
    input_lines = input_txt.splitlines()
    positions = set()
    for y, line in enumerate(input_lines):
        for x, symbol in enumerate(line):
            if symbol != "#":
                continue
            positions.add(IVec2(x, y))
    return positions


def solve(input_txt: str):
    nrows = len(input_txt.splitlines()[0])
    positions = parse(input_txt)
    n_squares = 0
    for i, current in enumerate(positions):
        candidates = positions.difference({current})
        for j in range(nrows):
            top_right = IVec2(current.x + j, current.y)
            bottom_left = IVec2(current.x, current.y + j)
            bottom_right = IVec2(current.x + j, current.y + j)
            if (
                top_right in candidates
                and bottom_left in candidates
                and bottom_right in candidates
            ):
                n_squares += 1

    return str(n_squares)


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
            """.#..#
.....
.....
.#..#
.....""",
            "1",
        ),
        (
            """.....
.....
.##..
.##..
.....""",
            "1",
        ),
        (
            """#..#
.##.
.##.
#..#""",
            "2",
        ),
        (
            """#...#
.....
..#.#
.....
#.#.#""",
            "2",
        ),
        (
            """#...#..
.......
..#...#
.......
#...#..
.......
..#...#""",
            "2",
        ),
        (
            """.##..
.##.#
.....
#.##.
..##.""",
            "2",
        ),
        (
            """#.#.#
.....
#.#.#
.....
#.#.#""",
            "5",
        ),
        (
            """#####
#####
#####
#####
#####""",
            "30",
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

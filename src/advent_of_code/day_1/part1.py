from collections import Counter
from pathlib import Path


def solve(input_txt: str):
    nums = input_txt.strip().splitlines()
    if len(nums) == 0:
        raise RuntimeError("Something is wrong with the input")
    counter = Counter(nums)
    print(counter)
    most_common = [int(x[0]) for x in sorted(counter.items(), key=lambda x: x[1])][-3:]
    print(most_common)
    return str(most_common[0] * most_common[1] * most_common[2])


if __name__ == "__main__":
    tests = [
        (
            """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76""",
            "186276",
        )
    ]

    for i, (test, expected) in enumerate(tests):
        print(f"Running {i}/{len(tests)}")
        result = solve(test)
        assert result == expected, f"{result} != {expected}"

    input_file = Path(__file__).parent / "input.txt"
    if input_file.exists():
        print(solve(input_file.read_text()))

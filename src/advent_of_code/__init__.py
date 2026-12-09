import argparse
from pathlib import Path

template = """
from pathlib import Path

def solve(input_txt: str):
    return ""


if __name__ == "__main__":
    tests = [
        ("", "")
    ]

    for i, (test, expected) in enumerate(tests):
        print(f"Running {i + 1}/{len(tests)}: ", end=" ")
        result = solve(test)
        assert result == expected, f"{result} != {expected}"
        print("OK")

    input_file = Path(__file__).parent / "input.txt"
    if input_file.exists():
        input_txt = input_file.read_text().strip()
        if not input_txt:
            raise RuntimeError("Something is wrong with the input")
        print(solve(input_txt))
""".strip()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("day", type=int)
    args = parser.parse_args()
    day_dir = Path(__file__).parent / f"day_{args.day}"
    day_dir.mkdir(exist_ok=True)
    (day_dir / "__init__.py").touch(exist_ok=True)
    (day_dir / "input.txt").touch(exist_ok=True)
    if not (day_dir / "part1.py").exists():
        (day_dir / "part1.py").write_text(template)
    if not (day_dir / "part2.py").exists():
        (day_dir / "part2.py").write_text(template)

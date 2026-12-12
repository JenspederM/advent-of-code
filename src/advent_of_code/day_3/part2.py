from pathlib import Path


def solve(input_txt: str):
    return ""


if __name__ == "__main__":
    tests = [("", "")]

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

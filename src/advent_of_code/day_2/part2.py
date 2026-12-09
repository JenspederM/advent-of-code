from pathlib import Path

waypoints = "roygbv"


def rearrange(input_txt: str) -> str:
    wp_order = waypoints[1:] + waypoints[0]
    return "".join(sorted(input_txt, key=lambda c: wp_order.index(c), reverse=True))


def solve(input_txt: str):
    input_txt = rearrange(input_txt)
    total_steps = 0
    current_robot_position = "r"

    for next_position_for_robot in input_txt:
        curr_index = waypoints.index(current_robot_position)
        next_index = waypoints.index(next_position_for_robot)
        if next_index < curr_index:
            total_steps += 6 - curr_index + next_index
        elif curr_index != next_index:
            total_steps += next_index - curr_index
        else:
            total_steps += 6
        current_robot_position = next_position_for_robot

    return str(total_steps)


if __name__ == "__main__":
    tests = [
        ("rybryb", "32"),
        ("vrvbvg", "33"),
        ("groovyyoyo", "55"),
        ("roygbvroygbvroygbv", "103"),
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

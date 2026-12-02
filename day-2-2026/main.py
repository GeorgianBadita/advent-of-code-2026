import sys

IN_FILE_PATH = "./input.txt"


def read_file_as_string(file_path: str) -> list[str]:
    with open(file_path, "r") as file:
        lines = [line.rstrip("\n") for line in file]
        return lines


def validate_and_get_arg() -> str:
    if len(sys.argv) != 2:
        raise ValueError("Exactly one arg is expected")

    arg = sys.argv[1]

    if arg not in ["1", "2"]:
        raise ValueError(
            "Arg can only be 1 or 2 for part 1 or part 2 of the problem respectively"
        )

    return arg


def dist_between(instr1: str, instr2: str) -> int:
    order = "roygbv"
    in_order = order.find(instr2)
    current_in_order = order.find(instr1)

    if in_order > current_in_order:
        return in_order - current_in_order

    return len(order) - current_in_order + in_order


def solve_part_one(program: str) -> int:
    current = "r"
    total = 0
    for instruction in program:
        total += dist_between(current, instruction)
        current = instruction

    return total


def solve_part_two(program: str) -> int:
    counts = {}
    for instruction in program:
        counts[instruction] = counts.get(instruction, 0) + 1

    reconstructed_program = ""
    current = "r"
    while counts:
        if current in counts:
            reconstructed_program = (
                f"{reconstructed_program}{current * counts[current]}"
            )
            del counts[current]

        best_candidate = None
        jump_size = 0
        for instruction in counts.keys():
            dist = dist_between(current, instruction)
            if dist > jump_size:
                jump_size = dist
                best_candidate = instruction

        if best_candidate:
            current = best_candidate

    return solve_part_one(reconstructed_program)


def main():
    try:
        data = read_file_as_string(IN_FILE_PATH)[0]

        arg = validate_and_get_arg()

        if arg == "1":
            print(solve_part_one(data))
        else:
            print(solve_part_two(data))

    except (FileNotFoundError, ValueError) as e:
        print(f"Error: {e}")
        raise
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        raise


if __name__ == "__main__":
    main()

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


def minimum_instruction_count(barcode: str) -> int:
    known_colors = [
        (position, color) for position, color in enumerate(barcode) if color != "?"
    ]

    for period in range(1, len(barcode)):
        instructions = [""] * period
        for position, color in known_colors:
            slot = position % period
            previous_color = instructions[slot]
            if previous_color != "" and previous_color != color:
                break
            instructions[slot] = color
        else:
            return period

    return max(1, len(barcode))


def part_one(codes: list[str]) -> int:
    return sum(minimum_instruction_count(code) for code in codes)


def part_two(codes: list[str]) -> int:
    return minimum_instruction_count("".join(codes))


def main():
    try:
        data = read_file_as_string(IN_FILE_PATH)
        arg = validate_and_get_arg()

        if arg == "1":
            print(part_one(data))
        else:
            print(part_two(data))

    except (FileNotFoundError, ValueError) as e:
        print(f"Error: {e}")
        raise
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        raise


if __name__ == "__main__":
    main()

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


def count_and_sort(parts: list[int], reverse: bool) -> int:
    freq = {}

    for part in parts:
        freq[part] = 1 + freq.get(part, 0)

    pairs = list(
        map(
            lambda x: x[0],
            sorted(list(freq.items()), key=lambda key: key[1], reverse=reverse),
        )
    )
    return pairs[0] * pairs[1] * pairs[2]


def solve_part_1(parts: list[int]) -> int:
    return count_and_sort(parts, reverse=True)


def solve_part_2(parts: list[int]) -> int:
    return count_and_sort(parts, reverse=False)


def main():
    try:
        data = [int(x) for x in read_file_as_string(IN_FILE_PATH)]

        arg = validate_and_get_arg()

        if arg == "1":
            print(solve_part_1(data))
        else:
            print(solve_part_2(data))

    except (FileNotFoundError, ValueError) as e:
        print(f"Error: {e}")
        raise
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        raise


if __name__ == "__main__":
    main()

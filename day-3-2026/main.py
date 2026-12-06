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


def validate_coords(grid: list[list[str]], x: int, y: int) -> bool:
    return x >= 0 and x < len(grid) and y >= 0 and y < len(grid[0])


def count_squares(
    grid: list[list[str]], x: int, y: int, dx: list[int], dy: list[int]
) -> int:
    total_squares = 0

    for dir in range(len(dx)):
        new_x, new_y = x + dx[dir], y + dy[dir]

        while validate_coords(grid, new_x, new_y):
            coords = [(x, y), (new_x, new_y), (new_x, y), (x, new_y)]

            if grid[new_x][new_y] != "#" or not all(
                [validate_coords(grid, x, y) for x, y in coords]
            ):
                new_x += dx[dir]
                new_y += dy[dir]
                continue

            if all(
                [
                    value == "#"
                    for value in [
                        grid[x][y],
                        grid[new_x][new_y],
                        grid[new_x][y],
                        grid[x][new_y],
                    ]
                ]
            ):
                total_squares += 1
            new_x += dx[dir]
            new_y += dy[dir]

    return total_squares


def solve_part_one(grid: list[list[str]]) -> int:
    total = 0
    dx = [-1, 1, 1, -1]
    dy = [-1, 1, -1, 1]

    for idx, line in enumerate(grid):
        for jdx, val in enumerate(line):
            if val == "#":
                total += count_squares(grid, idx, jdx, dx, dy)
                grid[idx][jdx] = "."

    return total


def solve_part_two(grid: list[list[str]]) -> int:
    total = 0
    trees = [
        (x, y)
        for x in range(len(grid))
        for y in range(len(grid[0]))
        if grid[x][y] == "#"
    ]
    for idx in range(len(trees) - 1):
        for jdx in range(idx + 1, len(trees)):
            r1, c1 = trees[idx]
            r3, c3 = trees[jdx]
            r2, c2 = ((r1 + r3) - (c1 - c3)) / 2, ((c1 + c3) + (r1 - r3)) / 2
            r4, c4 = ((r1 + r3) + (c1 - c3)) / 2, ((c1 + c3) - (r1 - r3)) / 2

            if (
                int(r2) != r2
                or int(c2) != c2
                or int(r4) != r4
                or int(c4) != c4
                or not validate_coords(grid, int(r2), int(c2))
                or not validate_coords(grid, int(r4), int(c4))
                or grid[int(r2)][int(c2)] != "#"
                or grid[int(r4)][int(c4)] != "#"
            ):
                continue

            total += 1

    return total // 2


def main():
    try:
        data = [list(line) for line in read_file_as_string(IN_FILE_PATH)]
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

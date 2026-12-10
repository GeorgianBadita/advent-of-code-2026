import sys
from abc import abstractmethod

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


class Op:
    @abstractmethod
    def apply_op(self, val: int) -> int:
        raise NotImplementedError("Op not implemented")

    def apply_op_v2(self, val: int) -> int:
        result = self.apply_op(val)
        return val if abs(result) > 9999 else result


class AppendOp(Op):
    def __init__(self, append_value: int) -> None:
        super().__init__()
        self._append_value = append_value

    def apply_op(self, val: int) -> int:
        # doing it lazily
        return int(f"{val}{self._append_value}")

    def __str__(self) -> str:
        return f"[{self._append_value}]"


class MultiplyOp(Op):
    def __init__(self, mul_value: int) -> None:
        super().__init__()
        self._mul_value = mul_value

    def apply_op(self, val: int) -> int:
        return val * self._mul_value

    def __str__(self) -> str:
        return f"[*{self._mul_value}]"


class DivOp(Op):
    def __init__(self, div_value: int) -> None:
        super().__init__()
        self._div_value = div_value

    def apply_op(self, val: int) -> int:
        return val // self._div_value

    def __str__(self) -> str:
        return f"[/{self._div_value}]"


class ReplaceOp(Op):
    def __init__(self, src_value: int, target_value: int) -> None:
        super().__init__()
        self._src_value = src_value
        self._target_value = target_value

    def apply_op(self, val: int) -> int:
        return int(str(val).replace(str(self._src_value), str(self._target_value)))

    def __str__(self) -> str:
        return f"[{self._src_value}->{self._target_value}]"


class OctOp(Op):
    def apply_op(self, val: int) -> int:
        if val == 0:
            return 0

        octal_digits = []
        while val:
            octal_digits.append(str(val % 8))
            val //= 8
        octal_digits.reverse()
        return int("".join(octal_digits))

    def __str__(self) -> str:
        return f"[oct]"


class BkcspOp(Op):
    def apply_op(self, val: int) -> int:
        return val // 10

    def __str__(self) -> str:
        return f"[bksp]"


def apply_op_chain(initial_val: int, ops: list[Op]) -> int:
    for op in ops:
        initial_val = op.apply_op(initial_val)
    return initial_val


def parse_ops(data: str) -> list[Op]:
    operations_strs = [op for op in data.split(" ") if op]
    operations = []
    for op in operations_strs:
        op = op[1:-1]
        if op[0] == "o":
            current_op = OctOp()
        elif op[0] == "b":
            current_op = BkcspOp()
        elif "->" in op:
            left, right = op.split("->")
            current_op = ReplaceOp(int(left), int(right))
        elif "/" in op:
            current_op = DivOp(int(op[1:]))
        elif "*" in op:
            current_op = MultiplyOp(int(op[1:]))
        else:
            current_op = AppendOp(int(op))
        operations.append(current_op)

    return operations


def insert_on_every_position(n: int, onto: list[int]) -> list[list[int]]:
    all_lists = []
    for idx in range(len(onto)):
        all_lists.append(onto[:idx] + [n] + onto[idx:])
    return all_lists + [onto[:] + [n]]


def permutations(n: int, k: int, perm: list[int], res: list[list[int]]):
    if len(perm) == k:
        res.append(perm[:])
        return

    for num in range(1, n + 1):
        perm.append(num)
        permutations(n, k, perm, res)
        perm.pop()


def subsets_at_most_k(n: int, k: int) -> list[list[int]]:
    if n == 0:
        return [[]]

    without_n = subsets_at_most_k(n - 1, k)
    of_size_le_k = [x for x in without_n if len(x) <= k]
    with_n = [[n] + x for x in without_n]
    of_size_le_k_with_n = [x for x in with_n if len(x) <= k]

    return [x for x in of_size_le_k + of_size_le_k_with_n if len(x) <= k]


def solve_part_one(operations: list[Op]) -> int:
    all_numbers = set()
    subsets = subsets_at_most_k(len(operations), 3)

    for subset in subsets:
        if not subset:
            continue

        subset_perms = []
        permutations(len(subset), len(subset), [], subset_perms)
        for perm in subset_perms:
            ops = [operations[subset[perm[idx] - 1] - 1] for idx in range(len(perm))]
            val = apply_op_chain(0, ops)
            if val not in all_numbers:
                all_numbers.add(val)

    return sum(all_numbers)


def solve_part_two(operations: list[Op]) -> int:
    seen = {0}
    frontier = {0}

    while True:
        frontier = {
            op.apply_op_v2(value) for value in frontier for op in operations
        } - seen
        if not frontier:
            break
        seen.update(frontier)

    return sum(seen)


def main():
    try:
        data = read_file_as_string(IN_FILE_PATH)

        arg = validate_and_get_arg()

        if arg == "1":
            print(solve_part_one(parse_ops(data[0])))
        else:
            print(solve_part_two(parse_ops(data[0])))

    except (FileNotFoundError, ValueError) as e:
        print(f"Error: {e}")
        raise
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        raise


if __name__ == "__main__":
    main()

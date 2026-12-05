from helpers import read_text
from itertools import product


class Operation():
    def __init__(self, str_op: str):
        self.str_op = str_op.strip('[]')

    def perform(self, val: int) -> int:
        if self.str_op[0] == "*":
            return val * int(self.str_op[1:])
        if self.str_op[0] == "/":
            return val // int(self.str_op[1:])
        if self.str_op == "oct":
            return int(oct(val)[2:])
        if self.str_op == "bksp":
            if not str(val)[:-1]:
                return 0
            return int(str(val)[:-1])
        translation = self.str_op.split('->')
        if len(translation) == 2:
            return int(str(val).replace(translation[0], translation[1]))
        return int(str(val) + self.str_op)

        
def main():
    op_list = read_text()[0].split()
    op_perms = set()
    unique_results = {0}
    for i in range(1, 4):
        op_perms = op_perms.union(set(product(op_list, repeat=i)))
    for op_sequence in op_perms:
        val = 0
        for op in op_sequence:
            val = Operation(op).perform(val)
        unique_results.add(val)
    print(f"p1: {sum(unique_results)}")

    full_result_set = {0}
    fresh_results = {0}
    p2_op_list = [Operation(l) for l in op_list]
    while True:
        temp_results = set()
        for fr in fresh_results:
            for op in p2_op_list:
                temp_result = op.perform(fr)
                if len(str(temp_result)) < 5:
                    temp_results.add(temp_result)

        fresh_results = fresh_results ^ temp_results

        full_result_len = len(full_result_set)
        full_result_set = full_result_set.union(temp_results)
        if len(full_result_set) == full_result_len:
            break

    print(f"p2: {sum(full_result_set)}")

if __name__ == "__main__":
    main()
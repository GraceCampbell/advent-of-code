import math
from collections import Counter


def count_items(puzzle_input, most=True):
    counter = Counter(puzzle_input)
    three_items = counter.most_common()[:3] if most else counter.most_common()[-3:]
    return math.prod([int(x[0]) for x in three_items])


if __name__ == '__main__':

    with open('input.txt', 'r') as f:
        input_split = f.read().split('<test>')
        vals = input_split[0].split('\n')[:-1]
        test_input = input_split[1].split('\n')[1:]

    assert count_items(test_input) == 186276
    assert count_items(test_input, most=False) == 193050

    print(count_items(vals))              # 392977760
    print(count_items(vals, most=False))  # 93999312

import re

from itertools import product


def push_button(display_val: int, button: str) -> int:
    if button == '[oct]':
        return int(oct(display_val)[2:])  # Skip '0o' prefix
    if button == '[bksp]':
        return int(str(display_val)[:-1]) if display_val >= 10 else 0

    button_vals = re.findall(r'\d+', str(button))
    if '->' in button:
        return int(str(display_val).replace(button_vals[0], button_vals[1]))

    button_val = int(button_vals[0])
    if '*' in button:
        return display_val * button_val
    if '/' in button:
        return display_val // button_val
    else:
        return int(str(display_val) + str(button_val))


def sum_reachable_numbers(puzzle_input, max_presses):
    reachable = set()
    beginnings = [x for x in puzzle_input if re.search(r'(\[0->\d])|(\[\d\])', x)]

    button_combos = set(
        [
            x for r in range(1, max_presses + 1) for x in product(puzzle_input, repeat=r)
            if x[0] in beginnings
        ]
    )
    for combo in button_combos:
        display_val = 0
        for button in combo:
            new_val = push_button(display_val, str(button))
            if len(str(new_val)) > 4:
                break
            display_val = new_val
        reachable.add(display_val)

    return sum(reachable)


if __name__ == '__main__':

    with open('input.txt', 'r') as f:
        vals = f.read().split(' ')

    test_input = '[9] [*9] [/2] [1->9] [oct] [bksp]'.split(' ')
    assert sum_reachable_numbers(test_input, 3) == 4268
    # assert sum_reachable_numbers(test_input, 12) == 35332647

    print(sum_reachable_numbers(vals, 3))
    # print(sum_reachable_numbers(vals))

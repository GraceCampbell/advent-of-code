import math
from itertools import chain, permutations, product


def part_one(puzzle_input):
    matrix = [list(x) for x in puzzle_input]
    tree_coords = [
        (i, j) for i in range(len(matrix)) for j in range(len(matrix[i]))
        if matrix[i][j] == '#'
    ]

    squares = 0
    possible_i = set([x[0] for x in tree_coords if x[0] > 0])
    for tree in tree_coords:
        x, y = tree
        possible_squares = [[(x, y), (x, y+i), (x+i, y+i), (x+i, y)] for i in possible_i]
        for square in possible_squares:
            if set(square).issubset(set(tree_coords)):
                squares += 1
    return squares


if __name__ == '__main__':

    with open('input.txt', 'r') as f:
        vals = f.read().split('\n')

    with open('test_input.txt', 'r') as f:
        tests = f.read().split('\n\n')

    for test in tests:
        expected = test.split('\n')[0]
        grid = test.split('\n')[1:]
        expected_part1, expected_part2 = [int(x) for x in expected.split(', ')]
        print('NEW GRID')
        print(grid, expected)

        assert part_one(grid) == expected_part1
        # assert part_two(grid) == expected_part2

    print(part_one(vals))
    # print(part_two(vals))

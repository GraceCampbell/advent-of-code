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


def part_two(puzzle_input):
    matrix = [list(x) for x in puzzle_input]
    tree_coords = [
        (i, j) for i in range(len(matrix)) for j in range(len(matrix[i]))
        if matrix[i][j] == '#'
    ]
    squares = set()
    possible_vals = set([x for x in chain.from_iterable(tree_coords) if x > 0])

    MAX_IDX = max(possible_vals)

    def get_all_movements(x, y, diff):
        all_movements = set([x, y])
        for var in (x, y):
            for sign in (-1, 1):
                movement = var + (diff * sign)
                if movement >= 0 and movement <= MAX_IDX:
                    all_movements.add(movement)
        return all_movements

    # If we're moving left to right, and j > i, then j - y has to be the diff.
    # If we're moving right to left, and j < i, then i - x has to be the diff.
    # The other one will be a**2 + b**2 = c** (rounded?)
    for tree in tree_coords:
        possible_squares = set()
        x, y = tree
        for i in possible_vals:
            possible_squares.add(tuple(sorted([(x, y), (x, y+i), (x+i, y+i), (x+i, y)])))
            for j in possible_vals:
                x_diff = abs(i - x)
                y_diff = abs(j - y)
                print('x_diff, y_diff', x_diff, y_diff)
                corners = tuple(sorted([(x, y), (i, j), (x + y_diff, y + x_diff), (i + y_diff, j + x_diff)]))
                if len(set(corners)) == 4:
                    possible_squares.add(corners)

                # possible_squares.add(tuple(sorted([(x, y), (i, j), (x - y_diff, y - x_diff), (i - y_diff, j - x_diff)])))
                # diff = max(abs(j-y), abs(i-x))
                # if diff > 0:
                #     if j - y % diff == 0:
                #         movements_xy = get_all_movements(x, y, diff)
                #         movements_ij = get_all_movements(i, j, diff)
                #         xy = list(permutations(movements_xy, r=2))
                #         ij = [val for val in list(permutations(movements_ij, r=2)) if val not in xy]
                #         print(xy, ij)
                #         for each in product(xy, ij):
                #             print('new square', each)
                #             new_square = tuple(sorted([(x, y), (i, j), *each]))
                #             if len(set(new_square)) == 4:
                #                 possible_squares.add(new_square)

        print('possible squares', possible_squares, 'tree coords', tree_coords)

        for square in possible_squares:
            print(square, tree_coords)
            if set(square).issubset(set(tree_coords)):
                squares.add(square)

    print(len(squares))
    print(squares)
    return len(squares)


# def part_two(puzzle_input):
#     matrix = [list(x) for x in puzzle_input]
#     tree_coords = [
#         (i, j) for i in range(len(matrix)) for j in range(len(matrix[i]))
#         if matrix[i][j] == '#'
#     ]
#     squares = set()
#     possible_vals = set([x for x in chain.from_iterable(tree_coords) if x > 0])
#
#     for tree in tree_coords:
#         good_corners = 1
#         x, y = tree
#         last_x_diff = 0
#         last_y_diff = 0
#         for tree2 in tree_coords:
#             if tree != tree2:
#                 x2, y2 = tree2
#                 x_diff = x2 - x
#                 y_diff = y2 - y
#                 must_have_diff = max(x_diff, y_diff)
#                 if y2 >= y and y2 > x2 and y2 - y == must_have_diff:
#                    good_corners += 1
#                 elif y2 > y and y2 < x2 and x2 - x == must_have_diff:
#                     good_corners += 1
#                 elif
#
#         if good_corners == 4:
#             squares += 0
#
#     print(squares)
#     return squares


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
        assert part_two(grid) == expected_part2

    # assert part_two(test_input) == None

    print(part_one(vals))
    # print(part_two(vals))

    # print(xy)
    # print(ij)
    # print(list(product(xy, ij)))

    # print('combined', list(permutations(xy + ij)))

    # if i != x and j != y and diff == j - y and x >= 0 and y >= 0 and i >= 0 and j >= 0:
    #     good_squares = [
    #         [(x, y), (i, j), (x + diff, y), (i + diff, j)],               # [1, 0, 1, 0]
    #         [(x, y), (i, j), (x, y + diff), (i, j + diff)],               # [0, 1, 0, 1]
    #         [(x, y), (i, j), (x + diff, y + diff), (i + diff, j + diff)], # [1, 1, 1, 1]
    #         [(x, y), (i, j), (x + diff, y - diff), (i + diff, j - diff)], # [1, -1, 1, -1]
    #         [(x, y), (i, j), (x - diff, y - diff), (i - diff, j - diff)], # [-1, -1, -1, -1]
    #         [(x, y), (i, j), (x - diff, y + diff), (i - diff, j + diff)], # [-1, 1, -1, 1]
    #         [(x, y), (i, j), (x, y - diff), (i, j - diff)],               # [0, -1, 0, -1]
    #         [(x, y), (i, j), (x - diff, y), (i - diff, j)],               # [-1, 0, -1, 0]
    #         [(x, y), (i, j), (x, y + diff), (i, j - diff)],               # [0, 1, 0, -1]
    #         [(x, y), (i, j), (x + diff, y), (i - diff, j)],               # [1, 0, -1, 0]
    #         [(x, y), (i, j), (x - diff, y), (i + diff, j)],               # [-1, 0, 1, 0]
    #         [(x, y), (i, j), (x + diff, y), (i - diff, j)],               # [1, 0, -1, 0]
    #         [(x, y), (i, j), (x, y - diff), (i, j + diff)],               # [0, -1, 0, 1]
    #         [(x, y), (i, j), (x, y - diff), (i, j + diff)],               # [0, -1, 0, 1]
    #         [(x,y), (i,j), (x-diff, y+diff), (i+diff, j-diff)],
    #         [(x, y), (i, j), (x + diff, y - diff), (i - diff, j + diff)],
    #     ]
    #     for square in good_squares:
    #         good = True
    #         if len(set(square)) == 4:
    #             for tree in square:
    #                 x, y = tree
    #                 if x >= 0 and y >= 0:
    #                     for tree2 in square:
    #                         x2, y2 = tree2
    #                         if x2 >= 0 and y2 >= 0:
    #                             if abs(y2-y) > abs(diff*2) or abs(x2-x) > abs(diff*2):
    #                                 good = False
    #         if good:
    #             possible_squares.add(tuple(sorted(square)))
    #             print(possible_squares)
    #             print('square is good\n')

# print(tree_coords)
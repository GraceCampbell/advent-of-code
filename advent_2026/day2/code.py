WAYPOINTS = 'roygbv'
STARTING_WAYPOINT = 'r'


def calculate_distance(x, y, length=len(WAYPOINTS)):
    distance = 0
    if y == x:
        distance += length
    elif y > x:
        distance += x + (length - y)
    else:
        distance += x - y
    return distance


def part_one(puzzle_input):
    total_distance = 0
    last_pos = 0
    for instruction in puzzle_input:
        pos = WAYPOINTS.find(instruction)
        total_distance += calculate_distance(pos, last_pos)
        last_pos = pos

    return total_distance


def part_two(puzzle_input):
    waypoint_map = str.maketrans(WAYPOINTS, '012345')
    waypoint_int = puzzle_input.translate(waypoint_map)

    total_distance = 0
    program_list = [int(x) for x in waypoint_int]

    while 0 in program_list:
        program_list.remove(0)
        total_distance += len(WAYPOINTS)

    last_pos = 0
    for pos in reversed(range(1, len(WAYPOINTS))):
        while pos in program_list:
            distance = calculate_distance(pos, last_pos)
            program_list.remove(pos)
            total_distance += distance
            last_pos = pos

    return total_distance


if __name__ == '__main__':

    with open('input.txt', 'r') as f:
        vals = f.read().strip()

    assert part_one('roygbv') == 11
    assert part_one('vbgyor') == 30
    assert part_one('vvvvvv') == 35

    assert part_two('rybryb') == 32
    assert part_two('vrvbvg') == 33
    assert part_two('groovyyoyo') == 55
    assert part_two('roygbvroygbvroygbv') == 103

    print(part_one(vals))  # 3419
    print(part_two(vals))  # 5467

#!/bin/bash

set -e

if [ -z "$1" ]; then
  echo "Usage: ./new_day.sh [year] <day>"
  echo "  e.g. ./new_day.sh day3"
  echo "  e.g. ./new_day.sh 2026 day3"
  exit 1
elif [ -n "$2" ]; then
  YEAR=$1
  DAY=$2
else
  YEAR=2026
  DAY=$1
fi

DIR="advent_${YEAR}/${DAY}"

if [ -d "$DIR" ]; then
  echo "Directory $DIR already exists."
  exit 1
fi

mkdir -p "$DIR"

cat > "$DIR/code.py" << 'EOF'
def part_one(puzzle_input):
    pass


def part_two(puzzle_input):
    pass


if __name__ == '__main__':

    with open('input.txt', 'r') as f:
        input_split = f.read().split('\n<test>\n')
        vals = input_split[0].split('\n')
        test_input = input_split[1].split('\n')

    assert part_one(test_input) == None
    # assert part_two(test_input) == None

    print(part_one(vals))
    # print(part_two(vals))
EOF

printf '<test>\n' > "$DIR/input.txt"

echo "Created $DIR/code.py and $DIR/input.txt"
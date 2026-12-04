from itertools import product


def _get_instruction(barcode):
    for i in range(len(barcode)):
        bar_slice = barcode[:i]
        repeated = (bar_slice * len(barcode))[:len(barcode)]
        if repeated == barcode:
            return i


def count_total_instructions(puzzle_input):
    colors = list('roygbv')
    total_instructions = 0
    for barcode in puzzle_input:
        barcode = list(barcode)
        if len(set(barcode)) == 1:
            total_instructions += 1
        elif len(set(barcode)) == len(barcode) and '?' not in barcode:
            total_instructions += len(barcode)
        else:
            question_marks = len([x for x in barcode if x == '?'])
            if question_marks > 0:
                options = product([c for c in colors if c in barcode], repeat=question_marks)
                instructions = set()
                for option in options:
                    it = iter(option)
                    new_barcode = [next(it) if x == '?' else x for x in barcode]
                    instruction = _get_instruction(new_barcode)
                    instructions.add(instruction if instruction else len(barcode))
                if len(instructions) > 0:
                    total_instructions += min(instructions) if len(instructions) > 0 else len(barcode)
            else:
                instruction = _get_instruction(barcode)
                total_instructions += instruction if instruction else len(barcode)

    return total_instructions


if __name__ == '__main__':

    with open('input.txt', 'r') as f:
        input_split = f.read().split('\n<test>\n')
        vals = input_split[0].split('\n')
        test_input = input_split[1].split('\n')

    assert count_total_instructions(test_input) == 31
    assert count_total_instructions([''.join(test_input)]) == 16

    print(count_total_instructions(vals))
    print(count_total_instructions([''.join(vals)]))

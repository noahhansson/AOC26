from itertools import accumulate, permutations

def part1(data: str) -> int:
    total = 0
    for barcode in data:
        total += find_match(barcode)
    return total


def part2(data: str) -> int:
    print(data)
    return 0

def match(sequence: str, barcode: str) -> bool:
    repeated = (sequence * (len(barcode) // len(sequence) + 1))[0:len(barcode)]
    for c1, c2 in zip(repeated, barcode, strict=False):
        if (c2 == "?"):
            continue
        if c1 != c2:
            return False
    return True

def find_match(barcode: str) -> int:
    for sequence in accumulate(barcode):
        n_illegible = sequence.count("?")
        possible_fills = permutations("roygbv", n_illegible)
        if n_illegible == 0:
            if match(sequence, barcode):
                print(sequence, barcode)
                return len(sequence)
        else:
            for fill in possible_fills:
                possible_sequence = sequence
                for c in fill:
                    idx = possible_sequence.find("?")
                    possible_sequence = possible_sequence[:idx] + c + possible_sequence[idx + 1:]
                if match(possible_sequence, barcode):
                    print(possible_sequence, barcode)
                    return len(sequence)

    print(f"ERROR: {barcode}")
    return -1
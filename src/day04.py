def part1(data: str) -> int:
    total = 0
    for barcode in data:
        total += find_match(barcode)
    return total


def part2(data: str) -> int:
    barcode = "".join(data)
    return find_match(barcode)


def find_match(barcode: str) -> int:
    for sequence_length in range(1, len(barcode) + 1):
        partitions = [
            barcode[i : i + sequence_length]
            for i in range(0, len(barcode), sequence_length)
        ]
        partitions_padded = [p.ljust(sequence_length, "?") for p in partitions]
        is_valid = True
        for c in zip(*partitions_padded):
            if len(set(c) - {"?"}) > 1:
                is_valid = False
                break
        if is_valid:
            return sequence_length
    raise ValueError("Error")

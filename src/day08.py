import math


def part1(data: list[str]) -> str:
    seed, start, length = parse_data(data)
    return "".join(
        [seed_idx(idx, seed) for idx in range(start - 1, start - 1 + length)]
    )


def part2(data: list[str]) -> str:
    seed, start, length = parse_data(data)
    start += 100000000000000
    return "".join(
        [seed_idx(idx, seed) for idx in range(start - 1, start - 1 + length)]
    )


def seed_idx(i: int, seed: str) -> str:
    if i < len(seed):
        return seed[i]

    # Step that appended this index:
    # Use formula sum(1..N) = N(N+1)/s
    # Then solve quadratic formula
    p = 1
    q = -2 * (i - len(seed))
    n = math.floor(-p / 2 + math.sqrt((p / 2) ** 2 - q)) + 1

    # String length at previous step
    len_prev = len(seed) + n * (n - 1) // 2
    # Index relative the previously added part
    addition_idx = i - len_prev

    # Previously added part was [n - 1 : 2n - 1] in reverse
    # Subtract addition idx from 2n - 1 - 1 (Extra 1 due to non-inclusive)
    next_idx = 2 * n - 2 - addition_idx
    return seed_idx(next_idx, seed)


def parse_data(data: list[str]) -> tuple[str, int, int]:
    seed = data[0].split(": ")[1]
    start = int(data[1].split(": ")[1])
    length = int(data[2].split(": ")[1])
    return seed, start, length

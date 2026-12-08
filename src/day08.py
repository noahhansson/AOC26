import math

def part1(data: list[str]) -> str:
    seed, start, length = parse_data(data)
    print(seed, start, length)
    n = 1
    password = seed
    while True:
        segment = password[n-1:n-1+n]
        password += segment[::-1]
        n += 1
        if len(password) >= (start + length):
            break
    return password[start-1:start+length-1]

def part2(data: list[str]) -> str:
    seed, start, length = parse_data(data)
    start += 100000000000000
    return "".join([seed_idx(idx, seed) for idx in range(start - 1, start - 1 + length)])


def seed_idx(i: int, seed: str) -> str:
    if i < len(seed):
        return seed[i]

    # Step that appended this index:
    # Use formula sum(1..N) = N(N+1)/s
    # Then solve quadratic formula 
    p = 1
    q = -2 * (i - len(seed))
    n = math.floor(-p/2 + math.sqrt((p/2)**2 - q)) + 1

    # String length at previous step
    len_prev = len(seed) + n * (n - 1) // 2
    addition_idx = i - len_prev
    next_idx = n + (n - addition_idx) - 2
    return seed_idx(next_idx, seed)


def parse_data(data: list[str]) -> tuple[str, int, int]:
    seed = data[0].split(": ")[1]
    start = int(data[1].split(": ")[1])
    length = int(data[2].split(": ")[1])
    return seed, start, length
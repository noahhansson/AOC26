import argparse
import importlib
import sys
import time
from pathlib import Path

ROOT = Path(__file__).parent


def format_time(ns: int) -> str:
    for unit, size in (("min", 60e9), ("s", 1e9), ("ms", 1e6), ("µs", 1e3)):
        if ns >= size:
            return f"{ns / size:.3f} {unit}"
    return f"{ns:.3f} ns"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--day", "-d", type=int, required=True)
    parser.add_argument("--part", "-p", type=int, choices=[1, 2], required=True)
    parser.add_argument("--test", "-t", action="store_true")
    args = parser.parse_args()

    sys.path.insert(0, str(ROOT))
    module = importlib.import_module(f"src.day{args.day:02d}")
    suffix = "_test" if args.test else ""
    data = (ROOT / "input" / f"day{args.day:02d}{suffix}.txt").read_text().splitlines()
    start = time.perf_counter_ns()
    result = getattr(module, f"part{args.part}")(data)
    elapsed = time.perf_counter_ns() - start
    print(result)
    print(f"Runtime: {format_time(elapsed)}")


if __name__ == "__main__":
    main()

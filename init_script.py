import argparse
import shutil
from pathlib import Path

ROOT = Path(__file__).parent


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--day", "-d", type=int, required=True)
    args = parser.parse_args()

    name = f"day{args.day:02d}"
    script = ROOT / "src" / f"{name}.py"
    inputs = [ROOT / "input" / f"{name}.txt", ROOT / "input" / f"{name}_test.txt"]

    if script.exists():
        print(f"Skipped {script.relative_to(ROOT)} (exists)")
    else:
        shutil.copy(ROOT / "src" / "template.py", script)
        print(f"Created {script.relative_to(ROOT)}")

    for path in inputs:
        if path.exists():
            print(f"Skipped {path.relative_to(ROOT)} (exists)")
        else:
            path.touch()
            print(f"Created {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

"""Create a right-aligned staircase of hash symbols."""

import argparse


def staircase(height: int) -> str:
    """Return a right-aligned staircase, or an empty string for height zero."""
    if height < 0:
        raise ValueError("The height cannot be negative.")
    return "\n".join(" " * (height - step) + "#" * step for step in range(1, height + 1))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("height", type=int, help="number of steps (zero or greater)")
    args = parser.parse_args()
    try:
        pattern = staircase(args.height)
    except ValueError as error:
        parser.error(str(error))
    if pattern:
        print(pattern)


if __name__ == "__main__":
    main()

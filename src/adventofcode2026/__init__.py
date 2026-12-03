from .days.day01 import three_most_and_least_common
from .days.day02 import day02p1, day02p2
from .days.day03 import csquare, csquare_part2


def main() -> None:
    print("Hello from adventofcode2026!\n\n")

    # Day 1
    print("Day 1 Results:")
    print(
        f"Most common Prod: {three_most_and_least_common()[0]}, Least common Prod: {three_most_and_least_common()[1]}\n"
    )

    # Day 2
    print("Day 2 Results:")
    print(f"Steps given follow input: {day02p1()}")
    print(f"Maximum Plausible Steps given input: {day02p2()}\n")

    # Day 3
    print("Day 3 Results:")
    print(f"Total Afforested Suqarestree: {csquare()}")
    print(f"Diagonal Included count: {csquare_part2()}\n")


if __name__ == "__main__":
    main()

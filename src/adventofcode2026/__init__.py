from .days.day01 import three_most_and_least_common


def main() -> None:
    print("Hello from adventofcode2026!\n\n")

    # Day 1
    print("Day 1 Results:")
    print(
        f"Most common Prod: {three_most_and_least_common()[0]}, Least common Prod: {three_most_and_least_common()[1]}\n"
    )


if __name__ == "__main__":
    main()

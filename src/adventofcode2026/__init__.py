from .days.day01 import three_most_and_least_common
from .days.day02 import day02p1, day02p2
from .days.day03 import csquare, csquare_part2
from .days.day04 import min_instructions_fast, min_instructions
from .days.day05 import snumber, sanumber
from .days.day06 import light_2026, middle_light
from .days.day07 import location
from .days.day08 import word_pass, word_pass_extended
from .days.day09 import circuit_time, repair_time
from .days.day10 import broadcast_instructions, shelter_instructions
from .days.day11 import final_value, location_count
from .days.day12 import fewest_steps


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

    # Day 4
    print("Day 4 Results:")
    print(f"Minimum Instructions (Standard) p1 : {min_instructions()}")
    print(f"Minimum Instructions (Fast) p2 : {min_instructions_fast()}\n")

    # Day 5
    print("Day 5 Results:")
    print(f"Part 1 : {snumber()}")
    print(f"Part 2 : {sanumber()}\n")

    # Day 6
    print("Day 6 Results:")
    print(f"Middle Light ID: {middle_light()}")
    print(f"Light 2026 Coordinates: {light_2026()}\n")

    # Day 7
    print("Day 7 Results:")
    print(f"Shovel Coordinates: {location('SHOVEL')}")
    print(f"X Coordinates: {location('X')}\n")

    # Day 8
    print("Day 8 Results:")
    print(f"Password: {word_pass()}")
    print(f"Password (extended start): {word_pass_extended()}\n")

    # Day 9
    print("Day 9 Results:")
    print(f"Print Time: {repair_time()}")
    print(f"Circuit Print Time: {circuit_time()}\n")

    # Day 10
    print("Day 10 Results:")
    print(f"Product of minimum instructions: {shelter_instructions()}")
    print(f"Broadcast product: {broadcast_instructions()}\n")

    # Day 11
    print("Day 11 Results:")
    print(f"Final value: {final_value()}")
    print(f"Location count: {location_count()}\n")

    # Day 12
    print("Day 12 Results:")
    print(f"Fewest steps: {fewest_steps()}\n")


if __name__ == "__main__":
    main()

import sys

from stats import average_by_city, read_valid, warmest_city


def main():
    lines = sys.stdin.read().splitlines()
    records = read_valid(lines)
    city = warmest_city(records)

    print(len(records))
    print(0)
    print(f"{average_by_city(records)[city]:.1f}")


if __name__ == "__main__":
    main()

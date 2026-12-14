import sys

from stats import average_by_city, read_valid, warmest_city


def main():
    lines = sys.stdin.read().splitlines()
    records = read_valid(lines)
    skipped = sum(1 for line in lines if line.strip()) - len(records)
    city = warmest_city(records)
    averages = average_by_city(records)

    print(len(records))
    print(skipped)
    print(f"{averages.get(city, 0.0):.1f}")


if __name__ == "__main__":
    main()

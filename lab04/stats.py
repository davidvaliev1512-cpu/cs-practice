from collections import defaultdict
from statistics import mean


def parse_record(line: str) -> dict:
    city, temp, date = line.split(";")
    return {"city": city, "temp": float(temp), "date": date}


def read_valid(lines: list[str]) -> list[dict]:
    return [parse_record(line) for line in lines]


def average_by_city(records: list[dict]) -> dict:
    temperatures = defaultdict(list)
    for record in records:
        temperatures[record["city"]].append(record["temp"])
    return {city: mean(values) for city, values in temperatures.items()}


def warmest_city(records: list[dict]) -> str:
    averages = average_by_city(records)
    return max(averages, key=averages.__getitem__)

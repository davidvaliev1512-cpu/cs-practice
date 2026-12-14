from collections import defaultdict
from math import isfinite
from statistics import mean


def parse_record(line: str) -> dict:
    fields = line.split(";")
    if len(fields) != 3:
        raise ValueError("Ожидалось три поля: город;температура;дата")

    city, temp, date = (field.strip() for field in fields)
    if not city or not date:
        raise ValueError("Город и дата должны быть заполнены")

    try:
        temperature = float(temp)
    except ValueError as error:
        raise ValueError(f"Некорректная температура: {temp!r}") from error
    if not isfinite(temperature):
        raise ValueError(f"Температура должна быть конечным числом: {temp!r}")

    return {"city": city, "temp": temperature, "date": date}


def read_valid(lines: list[str]) -> list[dict]:
    records = []
    for line in lines:
        if not line.strip():
            continue
        try:
            record = parse_record(line)
        except ValueError:
            continue
        records.append(record)
    return records


def average_by_city(records: list[dict]) -> dict:
    temperatures = defaultdict(list)
    for record in records:
        temperatures[record["city"]].append(record["temp"])
    return {city: round(mean(values), 1) for city, values in temperatures.items()}


def warmest_city(records: list[dict]) -> str:
    averages = average_by_city(records)
    return min(averages, key=lambda city: (-averages[city], city), default="")

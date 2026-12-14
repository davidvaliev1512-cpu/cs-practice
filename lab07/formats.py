import csv
import json
from io import StringIO
from math import isfinite


def csv_to_records(text: str) -> list[dict]:
    rows = (row for row in csv.reader(StringIO(text, newline="")) if row)
    headers = [field.strip() for field in next(rows, [])]
    return [dict(zip(headers, (value.strip() for value in row))) for row in rows]


def _parse_scalar(value: str) -> str | int | float | bool:
    lowered = value.lower()
    if lowered in ("true", "yes"):
        return True
    if lowered in ("false", "no"):
        return False

    try:
        return int(value)
    except ValueError:
        pass

    try:
        number = float(value.replace(",", "."))
    except ValueError:
        return value
    return number if isfinite(number) else value


def parse_settings(lines: list[str]) -> dict:
    settings = {}
    current_list = None
    for raw_line in lines:
        line = raw_line.partition("#")[0].strip()
        if not line:
            continue

        if line.startswith("- "):
            if current_list is not None:
                current_list.append(_parse_scalar(line[2:].strip()))
            continue

        name, separator, value = line.partition(":")
        name = name.strip()
        if not separator or not name:
            continue

        value = value.strip()
        if value:
            settings[name] = _parse_scalar(value)
            current_list = None
        else:
            current_list = []
            settings[name] = current_list
    return settings


def merge_by_key(rows: list[dict], extra: dict, key: str = "id") -> list[dict]:
    merged = []
    for row in rows:
        details = extra.get(row[key], {}) if key in row else {}
        merged.append(details | row)
    return merged


def records_to_json(records: list[dict]) -> str:
    return json.dumps(records, ensure_ascii=False, indent=2, sort_keys=True)

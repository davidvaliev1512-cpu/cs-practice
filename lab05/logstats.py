from collections import Counter
from collections.abc import Iterable
from heapq import nsmallest


LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR"}


def parse_event(line: str) -> dict:
    parts = line.strip().split(maxsplit=2)
    if len(parts) != 3:
        raise ValueError("Ожидались время, уровень и сообщение")

    timestamp, level, message = parts
    if level not in LEVELS:
        raise ValueError(f"Неизвестный уровень журнала: {level}")

    return {"timestamp": timestamp, "level": level, "message": message}


def count_levels(lines: Iterable[str]) -> dict:
    counts = Counter()
    for line in lines:
        if not line.strip():
            continue
        try:
            event = parse_event(line)
        except ValueError:
            counts["BROKEN"] += 1
        else:
            counts[event["level"]] += 1
    return dict(counts)


def top_errors(lines: Iterable[str], n: int) -> list[list]:
    if n <= 0:
        return []

    counts = Counter()
    for line in lines:
        try:
            event = parse_event(line)
        except ValueError:
            continue
        if event["level"] == "ERROR":
            counts[event["message"]] += 1

    most_common = nsmallest(n, counts.items(), key=lambda item: (-item[1], item[0]))
    return [[message, count] for message, count in most_common]


def format_report(counts: dict, errors: list[list]) -> str:
    lines = ["Отчёт по журналу", ""]
    lines.extend(f"{level}: {counts[level]}" for level in sorted(counts))
    if counts:
        lines.append("")
    lines.append("Частые ошибки:")
    lines.extend(f"- {message} — {count}" for message, count in errors)
    return "\n".join(lines) + "\n"

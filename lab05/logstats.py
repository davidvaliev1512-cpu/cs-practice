LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR"}


def parse_event(line: str) -> dict:
    parts = line.strip().split(maxsplit=2)
    if len(parts) != 3:
        raise ValueError("Ожидались время, уровень и сообщение")

    timestamp, level, message = parts
    if level not in LEVELS:
        raise ValueError(f"Неизвестный уровень журнала: {level}")

    return {"timestamp": timestamp, "level": level, "message": message}

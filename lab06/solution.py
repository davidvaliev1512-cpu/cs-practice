def count_by_extension(paths: list[str]) -> dict[str, int]:
    counts = {}
    for path in paths:
        filename = path.rsplit("/", 1)[-1]
        _, separator, suffix = filename.rpartition(".")
        extension = suffix.lower() if separator else ""
        counts[extension] = counts.get(extension, 0) + 1
    return counts


def deepest_path(paths: list[str]) -> str:
    return min(paths, key=lambda path: (-path.count("/"), path), default="")


def human_size(n_bytes: int) -> str:
    if n_bytes < 1024:
        return f"{n_bytes} Б"

    factor = 1024
    for unit in ("КБ", "МБ", "ГБ"):
        if n_bytes < factor * 1024:
            return f"{n_bytes / factor:.1f} {unit}"
        factor *= 1024
    return f"{n_bytes / factor:.1f} ТБ"

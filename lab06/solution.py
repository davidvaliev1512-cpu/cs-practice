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

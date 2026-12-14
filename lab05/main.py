from pathlib import Path

from logstats import count_levels, format_report, top_errors


def main():
    directory = Path(__file__).resolve().parent
    path = Path(input().strip())
    if not path.is_absolute() and not path.exists():
        path = directory / path

    with open(path, encoding="utf-8") as log:
        counts = count_levels(log)
    with open(path, encoding="utf-8") as log:
        errors = top_errors(log, 3)

    report = format_report(counts, errors)
    with open(directory / "report.txt", "w", encoding="utf-8", newline="\n") as output:
        output.write(report)

    print(sum(counts.values()))
    print(counts.get("ERROR", 0))
    print(counts.get("BROKEN", 0))


if __name__ == "__main__":
    main()

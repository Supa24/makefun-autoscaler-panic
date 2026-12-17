"""Three-Word Production Outage Alert: exactly three words, then why."""

LINE = (
    "Autoscaler Panicked Publicly "
    "(300 new servers, all bravely serving one confused health check)"
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

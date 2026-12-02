
import csv
from pathlib import Path

def read_telemetry(file_path: Path) -> list[dict]:
    with file_path.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(
            line for line in file if line.strip()
        )
        return list(reader)


def calculate_average(records: list[dict]) -> float:
    if not records:
        raise ValueError("No telemetry records found.")

    values = [float(record["temperature"]) for record in records]

    return sum(values) / len(values)


def main() -> None:
    file_path = Path("data/telemetry.csv")

    records = read_telemetry(file_path)
    average = calculate_average(records)

    print("Embedded Telemetry Analyzer")
    print("---------------------------")
    print(f"Records processed: {len(records)}")
    print(f"Average temperature: {average:.2f} °C")


if __name__ == "__main__":
    main()

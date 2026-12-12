
import json
from pathlib import Path

from expense_analyzer.analyzer import (
    read_expenses,
    calculate_summary,
    generate_report,
    save_report
)


def main():
    project_folder = Path(__file__).resolve().parent.parent
    config_path = project_folder / "config.json"

    try:
        with open(config_path, "r", encoding="utf-8") as file:
            config = json.load(file)

        input_path = project_folder / config["input_file"]
        output_path = project_folder / config["output_file"]

        expenses, errors = read_expenses(input_path)

        summary = calculate_summary(expenses)

        report = generate_report(
            summary,
            config.get("currency", "INR")
        )

        print(report)

        save_report(report, output_path)

        if errors:
            print("\nDATA VALIDATION WARNINGS:")
            for error in errors:
                print(error)

    except (OSError, ValueError, KeyError, json.JSONDecodeError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()

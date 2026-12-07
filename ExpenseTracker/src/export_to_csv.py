import csv
import os


def export_to_csv(expenses, filename):
    project_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    csv_folder = os.path.join(project_dir, "data", "CsvExpenseFiles")

    os.makedirs(csv_folder, exist_ok=True)

    csv_filename = os.path.splitext(os.path.basename(filename))[0] + ".csv"

    csv_filepath = os.path.join(csv_folder, csv_filename)

    with open(csv_filepath, "w", newline="") as csv_file:
        writer = csv.DictWriter(
            csv_file,
            fieldnames=["date", "expense", "category"]
        )

        writer.writeheader()
        writer.writerows(expenses)

    print(f"Expenses exported to {csv_filepath}")
import datetime
from filter_expenses import filter_expenses
from export_to_csv import export_to_csv
from persistence.file_persister import FilePersister


class ExpenseTracker:

    def __init__(self):
        self.persister = FilePersister()

    def get_filepath(self, filename):
        return self.persister.get_filepath(filename)

    def validate_expense(self, expense):
        return int(expense)

    def validate_category(self, category):
        if not category.strip():
            raise ValueError("Category cannot be empty.")

        return category.strip()

    def validate_date(self, date):
        datetime.datetime.strptime(date, "%Y-%m-%d")
        return date

    def add_expense(self, filepath, expense, category, date):
        expense_entry = {
            "date": self.validate_date(date),
            "expense": self.validate_expense(expense),
            "category": self.validate_category(category)
        }

        self.persister.save_expense(filepath, expense_entry)

    def filter_expenses(self):
        filter_expenses()

    def export_expenses(self, filepath):
        expenses = self.persister.load_expenses(filepath)

        if not expenses:
            print("No expenses to export.")
            return

        export_to_csv(expenses, filepath)
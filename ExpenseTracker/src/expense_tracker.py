import datetime
from export_to_csv import export_to_csv
from persistence.persistence_wrapper import PersistenceWrapper
import mysql.connector

class ExpenseTracker:

    def __init__(self, file_persister, mysql_persister):
        self.file_persister = file_persister
        self.mysql_persister = mysql_persister

    def get_filepath(self, filename):
        return self.file_persister.get_filepath(filename)

    def validate_expense(self, expense):
        return int(expense)

    def validate_category(self, category):
        if not category.strip():
            raise ValueError("Category cannot be empty.")

        return category.strip()

    def validate_date(self, date):
        datetime.datetime.strptime(date, "%Y-%m-%d")
        return date

    def add_expense(self, filepath, expense, category, date,
                    storage="file"):

        expense_entry = {
            "date": self.validate_date(date),
            "expense": self.validate_expense(expense),
            "category": self.validate_category(category)
        }

        if storage not in ("file", "database", "both"):
            raise ValueError("Invalid storage method.")

        if storage in ("file", "both"):
            self.file_persister.save_expense(
                filepath, expense_entry
            )

        if storage in ("database", "both"):
            try:
                self.mysql_persister.save_expense(
                    None, expense_entry
                )

            except mysql.connector.Error as error:
                if storage == "both":
                    raise RuntimeError(
                        "Expense saved to JSON, but database "
                        f"saving failed: {error}"
                    ) from error

                raise

    def filter_expenses(self, search_date=None,
                        search_category=None, storage="file"):
    
        if storage == "database":
            expenses = self.mysql_persister.load_all_expenses()
        else:
            expenses = self.file_persister.load_all_expenses()

        matching_expenses = []

        for expense in expenses:
            date_matches = (
                search_date is None
                or expense["date"] == search_date
            )

            category_matches = (
                search_category is None
                or expense["category"].lower()
                == search_category.lower()
            )

            if date_matches and category_matches:
                matching_expenses.append(expense)

        return matching_expenses

    def export_expenses(self, filepath, storage="file"):
        if storage == "database":
            expenses = self.mysql_persister.load_all_expenses()
        else:
            expenses = self.file_persister.load_expenses(filepath)

        if not expenses:
            return None

        return export_to_csv(expenses, filepath)
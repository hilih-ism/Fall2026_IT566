import json
import os
from persistence.persistence_wrapper import PersistenceWrapper


class FilePersister(PersistenceWrapper):

    def load_expenses(self, filepath):
        if os.path.exists(filepath):
            with open(filepath, "r") as expense_file:
                expenses = json.load(expense_file)

            if isinstance(expenses, dict):
                expenses = [expenses]

            return expenses

        return []

    def save_expense(self, filepath, expense_entry):
        expenses = self.load_expenses(filepath)

        expenses.append(expense_entry)

        with open(filepath, "w") as expense_file:
            json.dump(expenses, expense_file, indent=4)

    def load_all_expenses(self):
        expense_folder = self.get_expense_folder()
        all_expenses = []

        for filename in os.listdir(expense_folder):
            if filename.endswith(".json"):
                filepath = os.path.join(expense_folder, filename)
                expenses = self.load_expenses(filepath)
                all_expenses.extend(expenses)

        return all_expenses

    def get_expense_folder(self):
        project_dir = os.path.dirname(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        )

        expense_folder = os.path.join(
            project_dir, "data", "JSONExpenseFiles"
        )

        os.makedirs(expense_folder, exist_ok=True)

        return expense_folder

    def get_filepath(self, filename):
        if not filename.endswith(".json"):
            filename += ".json"

        return os.path.join(self.get_expense_folder(), filename)
import json
import os


class FilePersister:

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
    
    def load_all_expenses(self, expense_folder):
        all_expenses = []

        for filename in os.listdir(expense_folder):
            if filename.endswith(".json"):
               filepath = os.path.join(expense_folder, filename)
               expenses = self.load_expenses(filepath)
               all_expenses.extend(expenses)

        return all_expenses
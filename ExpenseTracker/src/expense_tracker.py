from tracking import create_expense_entry
from filter_expenses import filter_expenses
from export_to_csv import export_to_csv


class ExpenseTracker:

    def add_expense(self, filepath):
        create_expense_entry(filepath)

    def filter_expenses(self):
        filter_expenses()

    def export_expenses(self, filepath):
        export_to_csv(filepath)
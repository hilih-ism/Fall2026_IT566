from expense_tracker import ExpenseTracker
import json
import mysql.connector

class CLIUserInterface:

    def __init__(self, tracker):
        self.expense_file = None
        self.tracker = tracker


    def start(self):
        while True:
            self.print_menu()
            choice = input("Choose an option: ")

            try:
                self.process_choice(choice)

            except mysql.connector.Error as error:
                print(f"Database error: {error}")

            except FileNotFoundError:
                print("The selected file was not found.")

            except PermissionError:
                print("Permission denied when accessing the file.")

            except json.JSONDecodeError:
                print("The selected JSON file contains invalid data.")

            except OSError as error:
                print(f"File operation failed: {error}")

            except ValueError as error:
                print(f"Invalid input: {error}")

            except RuntimeError as error:
                print(error)

            if choice == "5":
                break


    def print_menu(self):
        print()
        print(f"Current file: {self.expense_file or 'Not selected'}")
        print("1. Enter new expenses")
        print("2. Filter expenses")
        print("3. Change expense file")
        print("4. Export expenses to CSV format")
        print("5. Exit")


    def process_choice(self, choice):
        if choice == "1":
            storage = self.choose_storage()

            if storage in ("file", "both"):
                if self.expense_file is None:
                    self.expense_file = self.choose_expense_file()

            self.create_expense_entry(self.expense_file, storage)

        elif choice == "2":
            self.filter_expenses()

        elif choice == "3":
            self.expense_file = self.choose_expense_file()

        elif choice == "4":
            storage = self.choose_source()

            if storage == "file":
                filepath = self.choose_expense_file()

            else:
                filepath = "database_expenses.json"

            csv_filepath = self.tracker.export_expenses(
                filepath, storage
            )

            if csv_filepath is None:
                print("No expenses to export.")
            else:
                print(f"Expenses exported to {csv_filepath}")

        elif choice == "5":
            print("Exiting application.")

        else:
            print("Invalid choice.")


    def choose_expense_file(self):
        filename = input("Enter expense file name: ")
        return self.tracker.get_filepath(filename)


    def create_expense_entry(self, filepath, storage):
        while True:
            try:
                entry_expense = self.tracker.validate_expense(
                    input("Enter your expense: ")
                )
                break
            except ValueError:
                print("Invalid expense. Enter a whole number.")

        while True:
            try:
                entry_category = self.tracker.validate_category(
                    input("Choose a category: ")
                )
                break
            except ValueError:
                print("Category cannot be empty.")

        while True:
            try:
                entry_date = self.tracker.validate_date(
                    input("Enter date (YYYY-MM-DD): ")
                )
                break
            except ValueError:
                print("Invalid date. Use YYYY-MM-DD.")

        self.tracker.add_expense(
            filepath,
            entry_expense,
            entry_category,
            entry_date,
            storage
        )

        print(
            f"Added expense: {entry_expense} "
            f"in category: {entry_category} "
            f"on date: {entry_date} "
            f"using storage: {storage}"
        )


    def filter_expenses(self):
        storage = self.choose_source()
        print("1. Filter by date")
        print("2. Filter by category")
        print("3. Filter by date and category")

        choice = input("Choose a filter option: ")

        search_date = None
        search_category = None

        if choice == "1":
            search_date = input("Enter date (YYYY-MM-DD): ")

        elif choice == "2":
            search_category = input("Enter category: ").strip()

        elif choice == "3":
            search_date = input("Enter date (YYYY-MM-DD): ")
            search_category = input("Enter category: ").strip()

        else:
            print("Invalid choice.")
            return

        expenses = self.tracker.filter_expenses(
            search_date, search_category, storage
        )

        if not expenses:
            print("No matching expenses found.")
            return

        for expense in expenses:
            print(
                f'{expense["date"]} | '
                f'{expense["expense"]} | '
                f'{expense["category"]}'
            )


    def choose_storage(self):
        while True:
            print("1. JSON file")
            print("2. MySQL database")
            print("3. Both")

            choice = input("Choose storage method: ")

            if choice == "1":
                return "file"

            elif choice == "2":
                return "database"

            elif choice == "3":
                return "both"

            else:
                print("Invalid choice.")
    
    def choose_source(self):
        while True:
            print("1. JSON file")
            print("2. MySQL database")

            choice = input("Choose expense source: ")

            if choice == "1":
                return "file"

            elif choice == "2":
                return "database"

            else:
                print("Invalid choice.")
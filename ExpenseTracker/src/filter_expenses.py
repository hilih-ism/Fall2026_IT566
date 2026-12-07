import os
from persistence.file_persister import FilePersister

def filter_expenses():
    project_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    expense_folder = os.path.join(project_dir, "data", "JSONExpenseFiles")

    print("1. Filter by date")
    print("2. Filter by category")
    print("3. Filter by date and category")

    choice = input("Choose a filter option: ")

    search_date = None
    search_category = None

    if choice == "1":
        search_date = input("Enter date (YYYY-MM-DD): ")

    elif choice == "2":
        search_category = input("Enter category: ")

    elif choice == "3":
        search_date = input("Enter date (YYYY-MM-DD): ")
        search_category = input("Enter category: ")

    else:
        print("Invalid choice.")
        return

    persister = FilePersister()
    expenses = persister.load_all_expenses(expense_folder)
    found = False

    for expense in expenses:
        date_matches = (
            search_date is None
            or expense["date"] == search_date
        )

        category_matches = (
            search_category is None
            or expense["category"].lower() == search_category.lower()
        )

        if date_matches and category_matches:
            print(
                f'{expense["date"]} | '
                f'{expense["expense"]} | '
                f'{expense["category"]}'
            )
            found = True

    if not found:
        print("No matching expenses found.")
from cli_user_interface import CLIUserInterface
from expense_tracker import ExpenseTracker
from persistence.file_persister import FilePersister


def main():
    persister = FilePersister()
    tracker = ExpenseTracker(persister)
    app = CLIUserInterface(tracker)
    app.start()


if __name__ == "__main__":
    main()
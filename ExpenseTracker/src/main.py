import argparse
from config_loader import load_config
from cli_user_interface import CLIUserInterface
from expense_tracker import ExpenseTracker
from persistence.file_persister import FilePersister
from persistence.mysql_persister import MySQLPersister


def main():
    parser = argparse.ArgumentParser(
        description="Expense Tracker Application")

    parser.add_argument(
        "--config",
        required=True,
        help="Path to the YAML configuration file"
    )

    args = parser.parse_args()

    config = load_config(args.config)

    persister = FilePersister()
    tracker = ExpenseTracker(persister)
    app = CLIUserInterface(tracker)
    app.start()


if __name__ == "__main__":
    main()
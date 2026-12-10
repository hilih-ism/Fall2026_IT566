# Expense Tracker

## Description

Expense Tracker is a Python command-line application that allows users
to record, store, filter, and export expenses. The application supports
both JSON file storage and MySQL database storage.

## Features

- Create dated expense entries.
- Categorize expenses.
- Save expenses to a JSON file, MySQL database, or both.
- Create and select different JSON expense files.
- Filter expenses by date, category, or both.
- Export expenses from JSON files or MySQL to CSV format.
- Validate user input and handle exceptions.

## Technologies Used

- Python
- MySQL
- MAMP
- JSON
- CSV
- YAML
- Pipenv
- Bash
- Git

## Project Architecture

The application follows a multi-module, multi-tier architecture
and uses object-oriented programming.

- **Presentation Tier:** Handles user interaction and menu navigation.
- **Business Logic Tier:** Handles expense validation, filtering,
  and coordination of application operations.
- **Persistence Tier:** Handles saving and retrieving expenses
  from JSON files and the MySQL database.

## Project Structure

```text
ExpenseTracker/
├── config/
│   └── database.example.yaml
├── database/
│   ├── create_database.sh
│   ├── create_database.sql
│   ├── drop_database.sh
│   └── drop_database.sql
├── data/
│   ├── JSONExpenseFiles/
│   └── CsvExpenseFiles/
├── src/
│   ├── persistence/
│   │   ├── __init__.py
│   │   ├── persistence_wrapper.py
│   │   ├── file_persister.py
│   │   └── mysql_persister.py
│   ├── main.py
│   ├── cli_user_interface.py
│   ├── expense_tracker.py
│   ├── config_loader.py
│   └── export_to_csv.py
├── .gitignore
├── .gitattributes
├── build.sh
├── Pipfile
├── Pipfile.lock
└── README.md
```

## Installation and Setup

### Prerequisites

- Python
- Pipenv
- MAMP or MAMP PRO
- MySQL command-line client
- Git Bash

### Install Dependencies

From the project directory, run:

```bash
bash build.sh install
```

### Configure the Database

Start the MySQL server in MAMP.

Copy the example configuration file:

```bash
cp config/database.example.yaml config/database.yaml
```

Update `database.yaml` with your MySQL connection settings:

```yaml
database:
  host: localhost
  port: 3306
  user: root
  password: "your_password"
  database: expense_tracker
```

Create the database and its tables:

```bash
bash build.sh create-db
```

## Database Structure

The database contains two related tables:

### Categories

- `category_id` — Primary key
- `category_name` — Unique category name

### Expenses

- `expense_id` — Primary key
- `expense_date` — Date of the expense
- `amount` — Expense amount
- `category_id` — Foreign key referencing the categories table

The tables have a one-to-many relationship, where one category
can be associated with multiple expenses.

## Running the Application

```bash
bash build.sh run
```

Alternatively:

```bash
pipenv run python src/main.py --config config/database.yaml
```

## Build Script Commands

| Command | Description |
|---|---|
| `bash build.sh install` | Install project dependencies |
| `bash build.sh run` | Run the application |
| `bash build.sh create-db` | Create the database and tables |
| `bash build.sh drop-db` | Delete the database and its contents |

## Data Storage and Security

Generated JSON and CSV files are excluded from version control.
The database configuration file containing actual credentials
is also excluded through `.gitignore`.

## Course Information

IT 566 — Scripting Techniques
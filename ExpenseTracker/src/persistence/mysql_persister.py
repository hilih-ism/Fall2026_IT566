import mysql.connector
from persistence.persistence_wrapper import PersistenceWrapper


class MySQLPersister(PersistenceWrapper):

    def __init__(self, config):
        self.config = config["database"]

    def connect(self):
        return mysql.connector.connect(**self.config)

    def save_expense(self, filepath, expense_entry):
        connection = self.connect()

        try:
            cursor = connection.cursor()

            # Insert category if it does not exist
            cursor.execute(
                """
                INSERT INTO categories (category_name)
                VALUES (%s)
                ON DUPLICATE KEY UPDATE category_id = category_id
                """,
                (expense_entry["category"],)
            )

            # Retrieve category ID
            cursor.execute(
                """
                SELECT category_id FROM categories
                WHERE category_name = %s
                """,
                (expense_entry["category"],)
            )

            category_id = cursor.fetchone()[0]

            # Insert expense
            cursor.execute(
                """
                INSERT INTO expenses
                (expense_date, amount, category_id)
                VALUES (%s, %s, %s)
                """,
                (
                    expense_entry["date"],
                    expense_entry["expense"],
                    category_id
                )
            )

            connection.commit()

        except mysql.connector.Error:
            connection.rollback()
            raise

        finally:
            connection.close()

    def load_expenses(self, filepath):
            return self.load_all_expenses()
    
    def load_all_expenses(self):
        connection = self.connect()

        try:
            cursor = connection.cursor(dictionary=True)

            cursor.execute(
                """
                SELECT
                    e.expense_date AS date,
                    e.amount AS expense,
                    c.category_name AS category
                FROM expenses e
                INNER JOIN categories c
                ON e.category_id = c.category_id
                """
            )

            expenses = cursor.fetchall()

            for expense in expenses:
                expense["date"] = expense["date"].isoformat()

            return expenses

        finally:
            connection.close()
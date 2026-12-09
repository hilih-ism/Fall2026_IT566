import mysql.connector
from persistence.persistence_wrapper import PersistenceWrapper


class MySQLPersister(PersistenceWrapper):

    def __init__(self, config):
        self.config = config["database"]

    def connect(self):
        return mysql.connector.connect(**self.config)

    def save_expense(self, filepath, expense_entry):
        raise NotImplementedError

    def load_expenses(self, filepath):
        raise NotImplementedError

    def load_all_expenses(self):
        raise NotImplementedError
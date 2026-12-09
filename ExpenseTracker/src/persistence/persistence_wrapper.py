from abc import ABC, abstractmethod


class PersistenceWrapper(ABC):

    @abstractmethod
    def save_expense(self, filepath, expense_entry):
        pass

    @abstractmethod
    def load_expenses(self, filepath):
        pass

    @abstractmethod
    def load_all_expenses(self):
        pass
from expense import Expense
from expense import CSVExporter
from expense import JsonStorage
from expense import DatabaseStorage


def get_date(expense):
    return expense.date


class ExpenseServices:
    def __init__(self, database_settings):
        self.expenses = []
        self.database = DatabaseStorage(database_settings)


    
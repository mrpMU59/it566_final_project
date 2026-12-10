from expense import Expense
from expense import CSVExporter
from expense import JsonStorage
from expense import DatabaseStorage

DEFAULT_CATEGORY = "Uncategorized"
MAX_CATEGORY_LENGTH = 50 # the same size as the database column
MAX_DESCRIPTION_LENGTH = 250 # the same size as the database column

def get_date(expense):
    return expense.date


class ExpenseServices:
    def __init__(self, database_settings):
        self.expenses = []
        self.database = DatabaseStorage(database_settings)


    def add_expense(self, date, category, description, amount):
        category = category.strip()
        if category == "":
            category = DEFAULT_CATEGORY
        description = description.strip()

        if amount <= 0:
            raise ValueError("The amount must be greater than zero.")
        
        if len(category) > MAX_CATEGORY_LENGTH:
            raise  ValueError(
                f"The description can have at most {MAX_DESCRIPTION_LENGTH} characters."
            )

        expense = Expense(date, category, description, round(amount, 2))
        self.expenses.append(expense)
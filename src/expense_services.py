from expense import Expense
from csv_exporter import CSVExporter
from json_storage import JsonStorage
from database_storage import DatabaseStorage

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


    def get_expenses(self, start_date=None, end_date=None, category=""):
        results = []
        for expense in self.expenses:
            if start_date is not None and expense.date < start_date:
                continue
            if end_date is not None and expense.date > end_date:
                continue
            if category != "" and expense.category.lower() != category.lower():
                continue
            results.append(expense)

        results.sort(key=get_date) # https://docs.python.org/3/builtins/stdtypes.html#list.sort
        return results


    def get_total(self, expenses):
        total = 0

        for expense in expenses:
            total = total + expense.amount
        return total


    def count(self):
        return len(self.expenses)


    def save_to_file(self, filename):
        JsonStorage(filename).save_all(self.expenses)


    def load_from_file(self, filename):
        self.expenses = JsonStorage(filename).load_all()


    def save_to_database(self):
        self.database.save_all(self.expenses)


    def load_from_database(self):
        self.expenses = self.database.load_all()


    def export_to_csv(self, filename, expenses):
        CSVExporter(filename).export(expenses)
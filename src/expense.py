from datetime import datetime

DATE_FORMAT = "%Y-%m-%d"


class Expense:
    def __init__(self, date, category, description, amount):
        self.date = date
        self.category = category
        self.description = description
        self.amount = amount

    """ Converts this expense to a dictionary for JSON and CSV. """
    def to_dict(self): # https://www.geeksforgeeks.org/python/convert-class-object-to-json-in-python/
        return {
            "date": self.date.strftime(DATE_FORMAT), # https://docs.python.org/3/library/datetime.html#datetime.date.strftime
            "category": self.category,
            "description": self.description,
            "amount": self.amount,
        }

    """ Creates an Expense from a dictionary. """
    @classmethod
    def from_dict(cls, data):
        date = datetime.strptime(data["date"], DATE_FORMAT).date() # https://docs.python.org/3/library/datetime.html#datetime.date

        return cls(
            date,
            data["category"],
            data["description"],
            float(data["amount"]),
        )

    def __str__(self):
        return (f"{self.date.strftime(DATE_FORMAT):<12}"
                f"{self.category:<16}"
                f"{self.description:<20}"
                f"{self.amount:>8.2f}") # https://www.geeksforgeeks.org/python/string-alignment-in-python-f-string/
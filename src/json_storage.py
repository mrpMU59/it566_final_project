# Other references used:
# https://lectures.scientific-python.org/intro/language/exceptions.html
# # Computer Scripting Techniques with Python (1st ed.), Ch 11.2.3, 12.4.4

import json
import os

from expense import Expense

class JSONStorage:
    def __init__(self, filename):
        self.filename = filename

    def save_all(self, expenses):
        """ Write all of the expenses to the JSON file """

        data = []
        for expense in expenses:
            data.append(expense.to_dict())

        try:
            folder = os.path.dirname(self.filename) # https://docs.python.org/3/library/os.path.html#os.path.dirname
            
            if folder != "": # if folder does not exist, create it
                os.makedirs(folder, exist_ok=True) # https://docs.python.org/3/library/os.html#os.makedirs

            with open(self.filename, "w") as file:
                json.dump(data, file, indent=2) # https://www.geeksforgeeks.org/python/reading-and-writing-json-to-a-file-in-python/

        except OSError as error: # https://docs.python.org/3/builtins/exceptions.html
            raise OSError(
                f"Could not save '{self.filename}': {error}"
            ) from error

    def load_all(self):
        """ Read all of the JSON file and return a list of Expense objects """
        try:
            with open(self.filename, "r") as file:
                data = json.load(file) # https://www.geeksforgeeks.org/python/reading-and-writing-json-to-a-file-in-python/
        
        except FileNotFoundError as error:
            raise FileNotFoundError(
                f"File not found: '{self.filename}': {error}"
            ) from error

        except (OSError, json.JSONDecodeError) as error: # https://www.geeksforgeeks.org/python/json-parsing-errors-in-python/
            raise Exception(
                f"Could not read '{self.filename}': {error}"
            ) from error

        
        expenses = []
        try:
            for item in data:
                expenses.append(Expense.from_dict(item))
        
        except (KeyError, TypeError, ValueError) as error: # https://docs.python.org/3/builtins/exceptions.html
            raise Exception(
                "The file has missing or incorrect expense data."
            ) from error

        return expenses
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


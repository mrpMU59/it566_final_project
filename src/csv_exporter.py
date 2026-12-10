import csv
import os

class CSVExporter:

    HEADINGS = ["Date", "Category", "Description", "Amount"] # Computer Scripting Techniques with Python (1st ed.), Ch 11.2.3
    
    def __init__(self, filename):
        self.filename = filename


    def export(self, expenses):
        try:
            folder = os.path.dirname(self.filename) # https://docs.python.org/3/library/os.path.html#os.path.dirname
            
            if folder != "": # if folder does not exist, create it
                os.makedirs(folder, exist_ok=True) # https://docs.python.org/3/library/os.html#os.makedirs

            with open(self.filename, "w", newline="") as file:
                writer = csv.writer(file) # https://docs.python.org/3/library/csv.html#csv.writer
                writer.writerow(self.HEADINGS) # https://docs.python.org/3/library/csv.html#csv.writer
            
                for expense in expenses:
                    writer.writerow([expense.date.isoformat(), expense.category, expense.description, f"{expense.amount:.2f}"])

        except OSError as error: # https://docs.python.org/3/builtins/exceptions.html
            raise OSError(
                f"Could not export to '{self.filename}'. Is it open in Excel? ({error})"
            ) from error


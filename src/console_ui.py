from datetime import datetime

class ConsoleUI:
    def __init__(self, service, json_file, csv_file):
        self.service = service
        self.json_file = json_file
        self.csv_file = csv_file


    def show_menu(self):
        print()
        print("===== Expense Tracker =====")
        print("1. Add an expense")
        print("2. View expenses (with optional filters)")
        print("3. Open expenses (from a file or the database)")
        print("4. Save expenses (to a file, the database, or both)")
        print("5. Export expenses to CSV (for Excel)")
        print("6. Quit")
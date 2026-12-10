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


    def run_menu(self):
        while True:
            self.show_menu()
            choice = input("Choose an option (1-6): ").strip()

            if choice == "1":
                self.add_expense()
            elif choice == "2":
                self.view_expenses()
            elif choice == "3":
                self.open_expenses()
            elif choice == "4":
                self.save_expenses()
            elif choice == "5":
                self.export_csv()
            elif choice == "6":
                print("Goodbye!")
                break
            else:
                print("Please type a number from 1 to 6.")


    def ask_date(self, response, required):
        while True:
            text = input(response).strip()
            if text == "" and not required:
                return None

            try:
                return datetime.strptime(text, "%Y-%m-%d").date()
            except ValueError:
                print("Please use the format YYYY-MM-DD (example: 2026-09-15).")


    def ask_amount(self):
        while True:
            try:
                amount = float(input("Amount: "))
                if amount > 0:
                    return amount
            except ValueError:
                pass
            print("Please type a number greater than zero (example: 12.50).")


    def ask_filters(self):
        print("Leave a filter blank to skip it.")

        start = self.ask_date("Start date (YYYY-MM-DD): ", required=False)
        end = self.ask_date("End date(YYYY-MM-DD): ", required=False)
        category = input("Category: ").strip()

        return start, end, category


    def ask_filename(self, response, default):
        name = input(f"{response} (press Enter for {default}): ").strip()

        if name == "":
            return default
        
        return name


    def add_expense(self):
        date = self.ask_date("Date (YYYY-MM-DD): ", required=True)
        category = input("Category: ")
        description = input("Description: ")
        amount = self.ask_amount()

        try:
            self.service.add_expense(date, category, description, amount)
            print("Expense added!")
        except ValueError as error:
            print(f"Could not add the expense: {error}")


    def view_expenses(self):
        start, end, category = self.ask_filters()
        expenses = self.service.get_expenses(start, end, category)

        if len(expenses) == 0:
            print("No expenses to show.")
            return

        print()
        print("Date         Category        Description         Amount")
        print("-" * 60)
        for expense in expenses:
            print(expense)
        print("-" * 60)
        print(f"Total: {self.service.get_total(expenses):.2f}")


    def open_expenses(self):
        print("Open expenses from:")
        print("  1. A JSON file")
        print("  2. The database")
        print("  3. Cancel")

        try:
            choice = input("Choice: ")
        except ValueError:
            print("Please choose 1, 2, or 3.")

        if choice == "3":
            return

        
        if choice == "1":
            filename = self.ask_filename("File to open: ", self.json_file)
            self.service.load_from_file(filename)
        else:
            self.service.load_from_database()

        print(f"Loaded {self.service.count()} expenses.")


    def save_expenses(self):
        print("Save expenses to:")
        print("  1. A JSON file")
        print("  2. The database")
        print("  3. Both")
        print("  4. Cancel")

        choice = input("Choice: ")

        if choice == "1" or choice == "3":
            filename = self.ask_filename("Save file as: ", self.json_file)
            self.service.save_to_file(filename)
            print(f"Saved {self.service.count()} expenses to {filename}")

        if choice == "2" or choice == "3":
            self.service.save_to_database()
            print(f"Saved {self.service.count()} expenses to the database.")


    def export_csv(self):
        filename = self.ask_filename("CSV file name: ", self.csv_file)
        start, end, category = self.ask_filters()
        expenses = self.service.get_expenses(start, end, category)

        self.service.export_to_csv(filename, expenses)
        print(f"Exported {len(expenses)} expenses to {filename}")
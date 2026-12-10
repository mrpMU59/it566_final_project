import mysql.connector

from expense import Expense

class DatabaseStorage:
    def __init__(self, settings):
        self.settings = settings # connection settings


    def save_all(self, expenses):
        """ Replaces everything in the database with the given expenses. """
        connection = None

        try:
            connection = mysql.connector.connect(**self.settings) # settings listed from the config yaml file
            cursor = connection.cursor()

            cursor.execute("DELETE FROM expenses") # Computer Scripting Techniques with Python (1st ed.), Ch 23

            for expense in expenses:
                category_id = self.get_category_id(cursor, expense.category)
                cursor.execute("INSERT INTO expenses "
                               "(expense_date, category_id, description, amount) "
                               "VALUES (%s, %s, %s, %s)", # Computer Scripting Techniques with Python (1st ed.), Ch 23
                               (expense.date, category_id, expense.description, expense.amount))

            connection.commit()

        except mysql.connector.Error as error: 
            if connection is not None and connection.is_connected():
                connection.rollback()
            raise mysql.connector.Error(
                f"Could not save to the database. ({error})"
            ) from error

        finally:
            if connection is not None:
                connection.close()


    def get_category_id(self, cursor, name):
        cursor.execute("INSERT INTO categories (name) VALUES (%s)", (name,))
        
        return cursor.lastrowid # https://dev.mysql.com/doc/connector-python/en/connector-python-example-cursor-transaction.html


    def load_all(self):
        connection = None
        
        try:
            connection = mysql.connector.connect(**self.settings) # settings listed from the config yaml file
            cursor = connection.cursor()

            cursor.execute(
                "SELECT expenses.expense_date, categories.name, "
                "expenses.description, expenses.amount "
                "FROM expenses "
                "JOIN categories ON categories.id = expenses.category_id "
                "ORDER BY expenses.expense_date, expenses.id"
            )

            expenses = []
            for row in cursor.fetchall():
                expenses.append(Expense(row[0], row[1], row[2], float(row[3])))
            return expenses

        except mysql.connector.Error as error:
            raise mysql.connector.Error(
                f"Could not load from the database. ({error})"
            ) from error

        finally:
            if connection is not None:
                connection.close()
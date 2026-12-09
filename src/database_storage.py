import mysql.connector

from expense import Expense

class DatabaseStorage:
    def __init__(self, settings):
        self.settings = settings # connection settings
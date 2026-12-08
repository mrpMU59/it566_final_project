import json
import os

from expense import Expense

class JSONStorage:
    def __init__(self, filename):
        self.filename = filename

    

from datetime import datetime

class ConsoleUI:
    def __init__(self, service, json_file, csv_file):
        self.service = service
        self.json_file = json_file
        self.csv_file = csv_file
import sys
import yaml

from expense import ConsoleUI
from expense import ExpenseService

DEFAULT_CONFIG_FILE = "config/expense_tracker_config.yaml"

def main():
    config_file = DEFAULT_CONFIG_FILE
    
    if len(sys.argv) > 1:
        config_file = sys.argv[1]

    try:
        with open(config_file, "r") as file:
            config = yaml.safe_load(file)

        database_settings = config["database"]
        json_file = config["files"]["json"]
        csv_file = config["files"]["csv"]

    except (OSError, yaml.YAMLError, KeyError, TypeError) as error:
        print(f"Problem with the config file '{config_file}': {error}")
        sys.exit(1)


    service = ExpenseService(database_settings)
    ui = ConsoleUI(service, json_file, csv_file)
    ui.run_main()

if __name__ == "__main__":
    main()
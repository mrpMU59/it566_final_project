import sys
import yaml

from console_ui import ConsoleUI
from expense_services import ExpenseServices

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


    service = ExpenseServices(database_settings)
    ui = ConsoleUI(service, json_file, csv_file)
    ui.run_menu()

if __name__ == "__main__":
    main()
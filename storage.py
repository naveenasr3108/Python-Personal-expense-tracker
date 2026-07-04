import json
import os

FILE_NAME = "data.json"


def load_data():
    """Load data from JSON file."""

    if not os.path.exists(FILE_NAME):
        default_data = {
            "budget": 0,
            "transactions": []
        }

        with open(FILE_NAME, "w") as file:
            json.dump(default_data, file, indent=4)

        return default_data

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)

    except (json.JSONDecodeError, FileNotFoundError):
        return {
            "budget": 0,
            "transactions": []
        }


def save_data(data):
    """Save data into JSON file."""

    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)
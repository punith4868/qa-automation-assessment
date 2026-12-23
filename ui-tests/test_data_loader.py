import json
from pathlib import Path


def load_salary_data():
    file_path = Path(__file__).parent / "test_data" / "salary_data.json"

    with open(file_path, "r") as file:
        return json.load(file)
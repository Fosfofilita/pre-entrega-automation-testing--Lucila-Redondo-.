import csv
import json
import pathlib

DATA_DIR = pathlib.Path(__file__).resolve().parent.parent / "data"


def read_users_csv():
    with open(DATA_DIR / "users.csv", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


def read_productos_json():
    with open(DATA_DIR / "products.json", encoding="utf-8") as file:
        return json.load(file)

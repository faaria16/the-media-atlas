import json
from pathlib import Path

DATA_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "processed"
    / "movies_balanced_cleaned.json"
)


def load_movies():
    with open(DATA_PATH, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data["movies"]

import json
import os

from models.user import User

DATA_FILE = os.path.join("data", "data.json")


def load_users(path=DATA_FILE):
    """Read users from the JSON file. Return an empty list if there is no data yet."""
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError:
        raise ValueError(f"Data file '{path}' is corrupted. Fix or delete it and try again.")
    return [User.from_dict(u) for u in data.get("users", [])]


def save_users(users, path=DATA_FILE):
    """Write all users (with their projects and tasks) to the JSON file."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"users": [u.to_dict() for u in users]}, f, indent=2)
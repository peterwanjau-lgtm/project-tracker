import pytest

from models.user import User
from storage import load_users, save_users


def test_load_missing_file_returns_empty_list(tmp_path):
    path = tmp_path / "missing.json"
    assert load_users(str(path)) == []


def test_save_and_load_round_trip(tmp_path):
    path = str(tmp_path / "data.json")
    user = User("Alex")
    user.add_project("CLI Tool").add_task("Write tests")

    save_users([user], path)
    loaded = load_users(path)

    assert len(loaded) == 1
    assert loaded[0].name == "Alex"
    assert loaded[0].find_project("CLI Tool").find_task("Write tests") is not None


def test_save_creates_missing_folder(tmp_path):
    path = str(tmp_path / "nested" / "data.json")
    save_users([User("Alex")], path)
    assert len(load_users(path)) == 1


def test_load_corrupted_file_raises(tmp_path):
    path = tmp_path / "data.json"
    path.write_text("{ this is not valid json")
    with pytest.raises(ValueError):
        load_users(str(path))
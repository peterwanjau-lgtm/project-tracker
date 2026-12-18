import pytest

from models.task import Task
from models.project import Project
from models.user import User


def test_task_starts_not_done():
    assert Task("Buy milk").done is False


def test_task_complete():
    task = Task("Buy milk")
    task.complete()
    assert task.done is True


def test_task_round_trip():
    task = Task("Buy milk", done=True)
    copy = Task.from_dict(task.to_dict())
    assert copy.title == "Buy milk"
    assert copy.done is True


def test_project_add_and_find_task():
    project = Project("CLI Tool")
    project.add_task("Write tests")
    assert project.find_task("Write tests") is not None
    assert project.find_task("Missing") is None


def test_project_complete_task():
    project = Project("CLI Tool")
    project.add_task("Write tests")
    project.complete_task("Write tests")
    assert project.find_task("Write tests").done is True


def test_project_complete_missing_task_raises():
    project = Project("CLI Tool")
    with pytest.raises(ValueError):
        project.complete_task("Missing")


def test_user_add_project():
    user = User("Alex")
    user.add_project("CLI Tool")
    assert user.find_project("CLI Tool") is not None


def test_user_duplicate_project_raises():
    user = User("Alex")
    user.add_project("CLI Tool")
    with pytest.raises(ValueError):
        user.add_project("CLI Tool")


def test_user_round_trip():
    user = User("Alex")
    user.add_project("CLI Tool").add_task("Write tests")
    copy = User.from_dict(user.to_dict())
    assert copy.name == "Alex"
    assert copy.find_project("CLI Tool").find_task("Write tests") is not None
from models.task import Task


class Project:
    def __init__(self, title, tasks=None):
        self.title = title
        self.tasks = tasks if tasks is not None else []

    def add_task(self, title):
        task = Task(title)
        self.tasks.append(task)
        return task

    def find_task(self, title):
        for task in self.tasks:
            if task.title == title:
                return task
        return None

    def complete_task(self, title):
        task = self.find_task(title)
        if task is None:
            raise ValueError(f'Task "{title}" not found in project "{self.title}".')
        task.complete()
        return task

    def to_dict(self):
        return {
            "title": self.title,
            "tasks": [task.to_dict() for task in self.tasks],
        }

    @classmethod
    def from_dict(cls, data):
        tasks = [Task.from_dict(t) for t in data["tasks"]]
        return cls(data["title"], tasks)
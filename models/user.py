from models.project import Project


class User:
    def __init__(self, name, projects=None):
        self.name = name
        self.projects = projects if projects is not None else []

    def add_project(self, title):
        if self.find_project(title) is not None:
            raise ValueError(f'Project "{title}" already exists for user "{self.name}".')
        project = Project(title)
        self.projects.append(project)
        return project

    def find_project(self, title):
        for project in self.projects:
            if project.title == title:
                return project
        return None

    def to_dict(self):
        return {
            "name": self.name,
            "projects": [project.to_dict() for project in self.projects],
        }

    @classmethod
    def from_dict(cls, data):
        projects = [Project.from_dict(p) for p in data["projects"]]
        return cls(data["name"], projects)

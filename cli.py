import argparse
import sys

from rich.console import Console
from rich.table import Table

from models.user import User
from storage import load_users, save_users

console = Console()


# ---------- helpers ----------

def find_user(users, name):
    for user in users:
        if user.name == name:
            return user
    return None


def get_user(users, name):
    user = find_user(users, name)
    if user is None:
        raise ValueError(f'User "{name}" not found. Add them with: python cli.py add-user --name "{name}"')
    return user


def get_project(users, title, user_name=None):
    matches = []
    for user in users:
        if user_name is not None and user.name != user_name:
            continue
        project = user.find_project(title)
        if project is not None:
            matches.append(project)
    if not matches:
        raise ValueError(f'Project "{title}" not found.')
    if len(matches) > 1:
        raise ValueError(f'More than one project is called "{title}". Add --user to choose one.')
    return matches[0]


# ---------- command handlers ----------

def handle_add_user(args):
    users = load_users()
    if find_user(users, args.name) is not None:
        raise ValueError(f'User "{args.name}" already exists.')
    users.append(User(args.name))
    save_users(users)
    console.print(f'User "{args.name}" added.')


def handle_list_users(args):
    users = load_users()
    if not users:
        console.print("No users yet. Add one with: python cli.py add-user --name NAME")
        return
    table = Table(title="Users")
    table.add_column("Name")
    table.add_column("Projects", justify="right")
    for user in users:
        table.add_row(user.name, str(len(user.projects)))
    console.print(table)


def handle_add_project(args):
    users = load_users()
    user = get_user(users, args.user)
    user.add_project(args.title)
    save_users(users)
    console.print(f'Project "{args.title}" added to user "{args.user}".')


def handle_list_projects(args):
    users = load_users()
    user = get_user(users, args.user)
    if not user.projects:
        console.print(f'User "{args.user}" has no projects yet.')
        return
    table = Table(title=f"Projects for {user.name}")
    table.add_column("Title")
    table.add_column("Tasks done", justify="right")
    for project in user.projects:
        done = sum(1 for t in project.tasks if t.done)
        table.add_row(project.title, f"{done}/{len(project.tasks)}")
    console.print(table)


def handle_add_task(args):
    users = load_users()
    project = get_project(users, args.project, args.user)
    project.add_task(args.title)
    save_users(users)
    console.print(f'Task "{args.title}" added to project "{args.project}".')


def handle_list_tasks(args):
    users = load_users()
    project = get_project(users, args.project, args.user)
    if not project.tasks:
        console.print(f'Project "{args.project}" has no tasks yet.')
        return
    table = Table(title=f"Tasks in {project.title}")
    table.add_column("Title")
    table.add_column("Status")
    for task in project.tasks:
        table.add_row(task.title, "done" if task.done else "pending")
    console.print(table)


def handle_complete_task(args):
    users = load_users()
    project = get_project(users, args.project, args.user)
    project.complete_task(args.title)
    save_users(users)
    console.print(f'Task "{args.title}" marked as complete.')


# ---------- parser ----------

def build_parser():
    parser = argparse.ArgumentParser(description="Project management CLI tool")
    subparsers = parser.add_subparsers(dest="command")

    p = subparsers.add_parser("add-user", help="Add a new user")
    p.add_argument("--name", required=True, help="User name")
    p.set_defaults(func=handle_add_user)

    p = subparsers.add_parser("list-users", help="List all users")
    p.set_defaults(func=handle_list_users)

    p = subparsers.add_parser("add-project", help="Add a project to a user")
    p.add_argument("--user", required=True, help="Owner of the project")
    p.add_argument("--title", required=True, help="Project title")
    p.set_defaults(func=handle_add_project)

    p = subparsers.add_parser("list-projects", help="List a user's projects")
    p.add_argument("--user", required=True, help="User name")
    p.set_defaults(func=handle_list_projects)

    p = subparsers.add_parser("add-task", help="Add a task to a project")
    p.add_argument("--project", required=True, help="Project title")
    p.add_argument("--title", required=True, help="Task title")
    p.add_argument("--user", help="Project owner (only needed if titles clash)")
    p.set_defaults(func=handle_add_task)

    p = subparsers.add_parser("list-tasks", help="List the tasks in a project")
    p.add_argument("--project", required=True, help="Project title")
    p.add_argument("--user", help="Project owner (only needed if titles clash)")
    p.set_defaults(func=handle_list_tasks)

    p = subparsers.add_parser("complete-task", help="Mark a task as complete")
    p.add_argument("--project", required=True, help="Project title")
    p.add_argument("--title", required=True, help="Task title")
    p.add_argument("--user", help="Project owner (only needed if titles clash)")
    p.set_defaults(func=handle_complete_task)

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    try:
        args.func(args)
    except ValueError as error:
        console.print(f"Error: {error}", style="red", markup=False)
        sys.exit(1)


if __name__ == "__main__":
    main()
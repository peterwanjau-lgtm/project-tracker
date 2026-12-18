# Project Management CLI Tool

A command-line tool for managing users, projects, and tasks. Data is saved to a local JSON file, so it persists between runs.

## Features

- Create and list users
- Add projects to users and list a user's projects
- Add tasks to projects and mark them complete
- Data saved to `data/data.json`
- Friendly error messages and formatted tables (using `rich`)

## Project structure

```
project-tracker/
├── cli.py              # argparse subcommands
├── storage.py          # load/save JSON
├── models/
│   ├── user.py         # User (has many Projects)
│   ├── project.py      # Project (has many Tasks)
│   └── task.py         # Task
├── tests/              # pytest tests
├── data/               # data.json is created here
└── requirements.txt
```

## Setup

```bash
git clone <your-repo-url>
cd project-tracker
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
python cli.py                 # show help

python cli.py add-user --name "Alex"
python cli.py list-users

python cli.py add-project --user "Alex" --title "CLI Tool"
python cli.py list-projects --user "Alex"

python cli.py add-task --project "CLI Tool" --title "Implement add-task"
python cli.py list-tasks --project "CLI Tool"
python cli.py complete-task --project "CLI Tool" --title "Implement add-task"
```

If two users have projects with the same title, add `--user "Alex"` to `add-task`, `list-tasks`, or `complete-task`.

## Running the tests

```bash
pytest
```

## Design notes

- **One-to-many:** a User has many Projects, and a Project has many Tasks.
- Each model has `to_dict()` and `from_dict()` so the whole chain converts to and from JSON.
- Errors are raised as `ValueError` in the models and shown as one-line messages by the CLI.
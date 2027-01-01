# Task Tracker CLI

A simple command-line task tracker built in Python, based on the [roadmap.sh - Task Tracker](https://roadmap.sh/projects/task-tracker) project.

## Requirements

- Python 3.10+ (uses only the standard library; no external dependencies required)

## Setup

To run the CLI directly as `task_cli` (without `python3` or `.py`) on Linux/macOS, run these commands from the project directory:

```bash
chmod +x task_cli.py
mkdir -p ~/.local/bin
ln -sf "$(pwd)/task_cli.py" ~/.local/bin/task_cli
```

Make sure `~/.local/bin` is in your `$PATH`. If it isn't, add this line to your `~/.bashrc` or `~/.zshrc` and restart your terminal:

```bash
export PATH="$HOME/.local/bin:$PATH"
```

## Usage

```bash
# Add a new task
task_cli add "Buy groceries"

# Update a task
task_cli update 1 "Buy groceries and cook dinner"

# Delete a task
task_cli delete 1

# Mark a task as in progress or done
task_cli mark-in-progress 1
task_cli mark-done 1

# List all tasks
task_cli list

# List tasks by status (todo, in-progress, done)
task_cli list todo
task_cli list in-progress
task_cli list done
```

Tasks are stored in `tasks.json` in the current working directory.

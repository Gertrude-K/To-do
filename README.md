# To-do
Command-Line To-Do App

A small Python app for managing tasks from the terminal.

Requirements
Python 3
No extra packages
Usage

Run these from the folder that contains todo.py.

bash
python todo.py add "Finish assignment"   # add a task
python todo.py list                      # show all tasks
python todo.py done 1                    # mark task 1 as done
python todo.py delete 1                  # remove task 1
python todo.py --help                    # show help

On some systems, use python3 instead of python.

Example output
1. [ ] Finish assignment

A completed task shows [x].

Data storage

Tasks are saved in tasks.json, in the same folder as todo.py. Delete that file to start over.

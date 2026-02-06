import argparse
from core.task_manager import TaskManager
from core.note_manager import NoteManager

parser = argparse.ArgumentParser(description="DevManager CLI")
subparsers = parser.add_subparsers(dest="command")

# Task commands
task_parser = subparsers.add_parser("task")
task_parser.add_argument(
    "action",
    choices=["add", "list", "complete", "delete", "add-subtask", "list-subtasks"],
)
task_parser.add_argument("--title", help="Title of the task")
task_parser.add_argument("--id", type=int, help="Task ID")
task_parser.add_argument(
    "--parent-id", type=int, help="Parent task ID when creating a subtask"
)

# Note commands
note_parser = subparsers.add_parser("note")
note_parser.add_argument(
    "action", choices=["add", "list", "search", "add-folder", "list-folders"]
)
note_parser.add_argument("--content", help="Note content")
note_parser.add_argument("--tag", help="Tag to search")
note_parser.add_argument("--folder", help="Folder name")
note_parser.add_argument("--folder-id", type=int, help="Folder ID")

args = parser.parse_args()

tm = TaskManager()
nm = NoteManager()

if args.command == "task":
    if args.action == "add" and args.title:
        tm.add_task(args.title)
    elif args.action == "add-subtask" and args.title and args.parent_id is not None:
        tm.add_task(args.title, parent_id=args.parent_id)
    elif args.action == "list":
        for t in tm.list_tasks():
            print(t)
    elif args.action == "list-subtasks" and args.id is not None:
        for t in tm.list_subtasks(args.id):
            print(t)
    elif args.action == "complete" and args.id is not None:
        tm.complete_task(args.id)
    elif args.action == "delete" and args.id is not None:
        tm.delete_task(args.id)
elif args.command == "note":
    if args.action == "add" and args.content:
        nm.add_note(
            args.content,
            folder_name=args.folder,
            folder_id=args.folder_id,
        )
    elif args.action == "list":
        for n in nm.list_notes(folder_name=args.folder, folder_id=args.folder_id):
            print(n)
    elif args.action == "search" and args.tag:
        res = nm.search_notes(args.tag, folder_name=args.folder, folder_id=args.folder_id)
        if not res:
            print("No notes found.")
        for n in res:
            print(n)
    elif args.action == "add-folder" and args.folder:
        nm.add_folder(args.folder)
    elif args.action == "list-folders":
        for f in nm.list_folders():
            print(f)

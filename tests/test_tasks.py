from core.task_manager import TaskManager
import os

def test_add_and_list_tasks():
    tm = TaskManager()
    os.remove("tasks.json") if os.path.exists("tasks.json") else None
    tm = TaskManager()
    tm.add_task("Test Task")
    tasks = tm.list_tasks()
    assert len(tasks) == 1
    assert tasks[0]['title'] == "Test Task"

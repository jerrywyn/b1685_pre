from typing import Optional

from fastapi import FastAPI
from core.task_manager import TaskManager
from core.note_manager import NoteManager

app = FastAPI()
tm = TaskManager()
nm = NoteManager()

@app.post("/tasks")
def create_task(title: str, parent_id: Optional[int] = None):
    """
    创建任务；若提供 parent_id，则创建子任务。
    """
    return tm.add_task(title, parent_id=parent_id)

@app.get("/tasks")
def get_tasks(only_root: bool = False):
    """
    获取任务列表；可选仅返回顶层任务。
    """
    return tm.list_tasks(only_root=only_root)


@app.get("/tasks/{task_id}/subtasks")
def get_subtasks(task_id: int):
    """
    获取某个任务的所有子任务。
    """
    return tm.list_subtasks(task_id)

@app.post("/tasks/{task_id}/complete")
def complete_task(task_id: int):
    return tm.complete_task(task_id)

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    return tm.delete_task(task_id)

@app.post("/notes")
def create_note(
    content: str,
    folder_id: Optional[int] = None,
    folder_name: Optional[str] = None,
):
    """
    创建笔记，可选地指定文件夹（通过 ID 或名称）。
    """
    return nm.add_note(
        content,
        folder_name=folder_name,
        folder_id=folder_id,
    )


@app.get("/notes")
def get_notes(
    folder_id: Optional[int] = None,
    folder_name: Optional[str] = None,
):
    """
    获取所有笔记，或按文件夹过滤。
    """
    return nm.list_notes(folder_name=folder_name, folder_id=folder_id)


@app.get("/notes/search")
def search_notes(
    tag: str,
    folder_id: Optional[int] = None,
    folder_name: Optional[str] = None,
):
    """
    按 tag 搜索笔记，可选地限制在某个文件夹内。
    """
    return nm.search_notes(tag, folder_name=folder_name, folder_id=folder_id)


@app.post("/folders")
def create_folder(name: str):
    """
    创建（或返回已存在的）文件夹。
    """
    return nm.add_folder(name)


@app.get("/folders")
def get_folders():
    """
    获取所有文件夹列表。
    """
    return nm.list_folders()


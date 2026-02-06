from typing import Dict, List, Optional

from storage.db import SessionLocal, init_db
from storage.models import Task


class TaskManager:
    def __init__(self):
        # 确保数据库和表已初始化
        init_db()

    def _to_dict(self, task: Task) -> Dict:
        return {
            "id": task.id,
            "title": task.title,
            "completed": task.completed,
            "parent_id": task.parent_id,
        }

    def _list_to_dicts(self, tasks: List[Task]) -> List[Dict]:
        return [self._to_dict(t) for t in tasks]

    def add_task(self, title: str, parent_id: Optional[int] = None) -> Dict:
        """
        创建一个任务。如果提供 parent_id，则创建子任务。
        """
        session = SessionLocal()
        try:
            if parent_id is not None:
                # 确保父任务存在
                parent = session.query(Task).filter(Task.id == parent_id).first()
                if parent is None:
                    return {"error": "Parent task not found"}

            task = Task(title=title, completed=False, parent_id=parent_id)
            session.add(task)
            session.commit()
            session.refresh(task)
            return self._to_dict(task)
        finally:
            session.close()

    def list_tasks(self, only_root: bool = False) -> List[Dict]:
        """
        列出所有任务。若 only_root=True，则仅返回顶层任务（不含子任务）。
        """
        session = SessionLocal()
        try:
            query = session.query(Task)
            if only_root:
                query = query.filter(Task.parent_id.is_(None))
            tasks = query.order_by(Task.id).all()
            return self._list_to_dicts(tasks)
        finally:
            session.close()

    def list_subtasks(self, task_id: int) -> List[Dict]:
        """
        列出某个任务的所有子任务。
        """
        session = SessionLocal()
        try:
            subtasks = (
                session.query(Task)
                .filter(Task.parent_id == task_id)
                .order_by(Task.id)
                .all()
            )
            return self._list_to_dicts(subtasks)
        finally:
            session.close()

    def complete_task(self, task_id: int) -> Dict:
        session = SessionLocal()
        try:
            task = session.query(Task).filter(Task.id == task_id).first()
            if task is None:
                return {"error": "Task not found"}
            task.completed = True
            session.commit()
            session.refresh(task)
            return self._to_dict(task)
        finally:
            session.close()

    def delete_task(self, task_id: int) -> Dict:
        """
        删除任务及其子任务（通过 ORM 级联配置）。
        """
        session = SessionLocal()
        try:
            task = session.query(Task).filter(Task.id == task_id).first()
            if task is None:
                return {"error": "Task not found"}
            session.delete(task)
            session.commit()
            return {"status": "deleted"}
        finally:
            session.close()

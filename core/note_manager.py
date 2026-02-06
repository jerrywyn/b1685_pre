from typing import Dict, List, Optional

from storage.db import SessionLocal, init_db
from storage.models import Folder, Note


class NoteManager:
    def __init__(self):
        # 确保数据库和表已初始化
        init_db()

    def _note_to_dict(self, note: Note) -> Dict:
        return {
            "id": note.id,
            "content": note.content,
            "folder_id": note.folder_id,
            "folder_name": note.folder.name if note.folder else None,
        }

    def _notes_to_dicts(self, notes: List[Note]) -> List[Dict]:
        return [self._note_to_dict(n) for n in notes]

    def _folder_to_dict(self, folder: Folder) -> Dict:
        return {"id": folder.id, "name": folder.name}

    def _folders_to_dicts(self, folders: List[Folder]) -> List[Dict]:
        return [self._folder_to_dict(f) for f in folders]

    def _get_or_create_folder(
        self, session: SessionLocal, folder_name: Optional[str]
    ) -> Optional[Folder]:
        if not folder_name:
            return None
        folder = session.query(Folder).filter(Folder.name == folder_name).first()
        if folder is None:
            folder = Folder(name=folder_name)
            session.add(folder)
            session.commit()
            session.refresh(folder)
        return folder

    def add_note(
        self,
        content: str,
        folder_name: Optional[str] = None,
        folder_id: Optional[int] = None,
    ) -> Dict:
        """
        新增一条笔记。
        可选地绑定到某个文件夹（通过 folder_name 或 folder_id）。
        """
        session = SessionLocal()
        try:
            folder: Optional[Folder] = None
            if folder_id is not None:
                folder = session.query(Folder).filter(Folder.id == folder_id).first()
                if folder is None:
                    return {"error": "Folder not found"}
            elif folder_name:
                folder = self._get_or_create_folder(session, folder_name)

            note = Note(content=content, folder=folder)
            session.add(note)
            session.commit()
            session.refresh(note)
            return self._note_to_dict(note)
        finally:
            session.close()

    def list_notes(
        self,
        folder_name: Optional[str] = None,
        folder_id: Optional[int] = None,
    ) -> List[Dict]:
        """
        列出所有笔记，或按文件夹过滤。
        """
        session = SessionLocal()
        try:
            query = session.query(Note).join(Folder, isouter=True)
            if folder_id is not None:
                query = query.filter(Note.folder_id == folder_id)
            elif folder_name:
                query = query.filter(Folder.name == folder_name)

            notes = query.order_by(Note.id).all()
            return self._notes_to_dicts(notes)
        finally:
            session.close()

    def search_notes(
        self,
        tag: str,
        folder_name: Optional[str] = None,
        folder_id: Optional[int] = None,
    ) -> List[Dict]:
        """
        按内容中是否包含某个 tag 搜索笔记，可选地限制在某个文件夹内。
        """
        # 简单实现：先取出列表，再在 Python 层过滤
        notes = self.list_notes(folder_name=folder_name, folder_id=folder_id)
        return [note for note in notes if tag in note["content"]]

    # 文件夹管理：为 CLI / API 提供独立的文件夹操作
    def add_folder(self, name: str) -> Dict:
        session = SessionLocal()
        try:
            existing = session.query(Folder).filter(Folder.name == name).first()
            if existing:
                return self._folder_to_dict(existing)
            folder = Folder(name=name)
            session.add(folder)
            session.commit()
            session.refresh(folder)
            return self._folder_to_dict(folder)
        finally:
            session.close()

    def list_folders(self) -> List[Dict]:
        session = SessionLocal()
        try:
            folders = session.query(Folder).order_by(Folder.id).all()
            return self._folders_to_dicts(folders)
        finally:
            session.close()

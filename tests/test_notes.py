### devmanager/tests/test_notes.py
from core.note_manager import NoteManager
import os

def test_add_and_search_notes():
    nm = NoteManager()
    os.remove("notes.json") if os.path.exists("notes.json") else None
    nm = NoteManager()
    nm.add_note("Fix bug in feature @urgent")
    results = nm.search_notes("@urgent")
    assert len(results) == 1
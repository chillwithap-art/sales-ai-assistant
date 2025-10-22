import json
import os
from threading import Lock

class MemoryManager:
    def __init__(self, filepath):
        self.filepath = filepath
        self.lock = Lock()
        self._ensure_file()

    def _ensure_file(self):
        """Ensure the memory file exists and has valid structure."""
        if not os.path.exists(self.filepath):
            with open(self.filepath, "w", encoding="utf-8") as f:
                json.dump({}, f, indent=2)
        else:
            try:
                with open(self.filepath, "r", encoding="utf-8") as f:
                    data = json.load(f)
                if not isinstance(data, dict):
                    raise ValueError("Invalid format")
            except Exception:
                # Auto-repair if corrupted
                with open(self.filepath, "w", encoding="utf-8") as f:
                    json.dump({}, f, indent=2)

    def _read(self):
        with self.lock:
            with open(self.filepath, "r", encoding="utf-8") as f:
                try:
                    data = json.load(f)
                    if not isinstance(data, dict):
                        raise ValueError
                    return data
                except Exception:
                    return {}

    def _write(self, data):
        with self.lock:
            with open(self.filepath, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)

    def load(self, conversation_id):
        """Load all messages for a given conversation_id."""
        data = self._read()
        return data.get(conversation_id, [])

    def add_message(self, conversation_id, role, content):
        """Append a message to the conversation memory."""
        data = self._read()
        if conversation_id not in data:
            data[conversation_id] = []
        data[conversation_id].append({"role": role, "content": content})
        self._write(data)

    def clear(self, conversation_id):
        """Clear the memory for a specific conversation."""
        data = self._read()
        if conversation_id in data:
            del data[conversation_id]
            self._write(data)

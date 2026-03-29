from typing import List, Dict


class MemoryManager:
    def __init__(self) -> None:
        self.history: List[Dict[str, str]] = []

    def add_user_message(self, content: str) -> None:
        self.history.append({"role": "user", "content": content})

    def add_assistant_message(self, content: str) -> None:
        self.history.append({"role": "assistant", "content": content})

    def add_tool_message(self, tool_name: str, content: str) -> None:
        self.history.append({
            "role": "tool",
            "tool_name": tool_name,
            "content": content
        })

    def get_history(self) -> List[Dict[str, str]]:
        return self.history

    def clear(self) -> None:
        self.history.clear()
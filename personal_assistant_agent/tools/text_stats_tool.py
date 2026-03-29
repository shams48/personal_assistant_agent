from typing import Any, Dict
from tools.base_tool import BaseTool


class TextStatsTool(BaseTool):
    @property
    def name(self) -> str:
        return "text_stats"

    @property
    def description(self) -> str:
        return "Counts characters, words, and lines in a given text."

    def get_declaration(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "description": self.description,
            "parameters": {
                "type": "object",
                "properties": {
                    "text": {
                        "type": "string",
                        "description": "Text to analyze"
                    }
                },
                "required": ["text"]
            }
        }

    def execute(self, **kwargs) -> Dict[str, Any]:
        text = kwargs.get("text", "")

        return {
            "status": "success",
            "result": {
                "characters": len(text),
                "words": len(text.split()),
                "lines": len(text.splitlines()) if text else 0
            }
        }
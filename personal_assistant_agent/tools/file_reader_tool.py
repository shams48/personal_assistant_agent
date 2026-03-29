from typing import Any, Dict
from tools.base_tool import BaseTool


class FileReaderTool(BaseTool):
    @property
    def name(self) -> str:
        return "read_file"

    @property
    def description(self) -> str:
        return "Reads the content of a local text file."

    def get_declaration(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "description": self.description,
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "Path to a local text file"
                    }
                },
                "required": ["file_path"]
            }
        }

    def execute(self, **kwargs) -> Dict[str, Any]:
        file_path = kwargs.get("file_path", "")

        try:
            with open(file_path, "r", encoding="utf-8") as file:
                content = file.read()

            return {
                "status": "success",
                "result": content
            }
        except Exception as e:
            return {
                "status": "error",
                "message": f"Could not read file: {str(e)}"
            }
from typing import Dict, Any
from tools.base_tool import BaseTool


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: Dict[str, BaseTool] = {}

    def register(self, tool: BaseTool) -> None:
        self._tools[tool.name] = tool

    def get_tool(self, tool_name: str) -> BaseTool | None:
        return self._tools.get(tool_name)

    def get_declarations(self) -> list[Dict[str, Any]]:
        return [tool.get_declaration() for tool in self._tools.values()]

    def execute_tool(self, tool_name: str, args: Dict[str, Any]) -> Dict[str, Any]:
        tool = self.get_tool(tool_name)
        if not tool:
            return {
                "status": "error",
                "message": f"Unknown tool: {tool_name}"
            }

        try:
            return tool.execute(**args)
        except Exception as e:
            return {
                "status": "error",
                "message": f"Tool execution failed: {str(e)}"
            }
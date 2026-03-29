from typing import Any, Dict
from tools.base_tool import BaseTool


class CalculatorTool(BaseTool):
    @property
    def name(self) -> str:
        return "calculator"

    @property
    def description(self) -> str:
        return "Evaluates basic mathematical expressions."

    def get_declaration(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "description": self.description,
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "A mathematical expression, for example: 2 + 3 * 5"
                    }
                },
                "required": ["expression"]
            }
        }

    def execute(self, **kwargs) -> Dict[str, Any]:
        expression = kwargs.get("expression", "")

        try:
            allowed_names = {}
            result = eval(expression, {"__builtins__": {}}, allowed_names)
            return {
                "status": "success",
                "result": result
            }
        except Exception as e:
            return {
                "status": "error",
                "message": f"Invalid expression: {str(e)}"
            }
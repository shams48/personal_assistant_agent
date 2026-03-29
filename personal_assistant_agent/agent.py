import json
import os

import google.generativeai as genai

from memory_manager import MemoryManager
from tool_registry import ToolRegistry


class Agent:
    def __init__(self, memory: MemoryManager, registry: ToolRegistry) -> None:
        self.memory = memory
        self.registry = registry

        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY is not set in environment variables.")

        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel("gemini-2.5-flash")

        self.system_prompt = (
            "You are a helpful personal assistant. "
            "You can answer directly or use tools when needed. "
            "Use tools only when necessary. "
            "When a tool is needed, respond ONLY in JSON with this format: "
            '{"action":"tool","tool_name":"name","args":{"key":"value"}} '
            "When no tool is needed, respond ONLY in JSON with this format: "
            '{"action":"final","answer":"your answer here"}'
        )

    def run(self, user_input: str) -> str:
        self.memory.add_user_message(user_input)

        prompt_parts = [self.system_prompt, "\nConversation history:\n"]

        for message in self.memory.get_history():
            if message["role"] == "user":
                prompt_parts.append(f'User: {message["content"]}')
            elif message["role"] == "assistant":
                prompt_parts.append(f'Assistant: {message["content"]}')
            elif message["role"] == "tool":
                prompt_parts.append(
                    f'Tool [{message["tool_name"]}] output: {message["content"]}'
                )

        prompt_parts.append(f"\nCurrent user request: {user_input}")
        prompt_parts.append("\nAvailable tools:\n")

        for declaration in self.registry.get_declarations():
            prompt_parts.append(json.dumps(declaration, indent=2))

        full_prompt = "\n".join(prompt_parts)

        try:
            response = self.model.generate_content(full_prompt)
            text = response.text.strip()

            data = json.loads(text)

            if data["action"] == "final":
                answer = data["answer"]
                self.memory.add_assistant_message(answer)
                return answer

            if data["action"] == "tool":
                tool_name = data["tool_name"]
                args = data.get("args", {})

                tool_result = self.registry.execute_tool(tool_name, args)
                self.memory.add_tool_message(tool_name, json.dumps(tool_result))

                follow_up_prompt = (
                    full_prompt
                    + f"\nTool execution result:\n{json.dumps(tool_result, indent=2)}"
                    + '\nNow respond ONLY in JSON with format: {"action":"final","answer":"..."}'
                )

                final_response = self.model.generate_content(follow_up_prompt)
                final_text = final_response.text.strip()
                final_data = json.loads(final_text)

                answer = final_data["answer"]
                self.memory.add_assistant_message(answer)
                return answer

            return "Unexpected response format from model."

        except Exception as e:
            return f"Agent error: {str(e)}"
import json
import os

import google.generativeai as genai

from memory_manager import MemoryManager
from tool_registry import ToolRegistry


class Agent:
    def __init__(self, memory: MemoryManager, registry: ToolRegistry) -> None:
        self.memory = memory
        self.registry = registry

        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY is not set in environment variables.")

        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel("gemini-2.5-flash")

        self.system_prompt = (
            "You are a helpful personal assistant. "
            "You can answer directly or use tools when needed. "
            "Use tools only when necessary. "
            "When a tool is needed, respond ONLY in JSON with this format: "
            '{"action":"tool","tool_name":"name","args":{"key":"value"}} '
            "When no tool is needed, respond ONLY in JSON with this format: "
            '{"action":"final","answer":"your answer here"}'
        )

    def run(self, user_input: str) -> str:
        self.memory.add_user_message(user_input)

        prompt_parts = [self.system_prompt, "\nConversation history:\n"]

        for message in self.memory.get_history():
            if message["role"] == "user":
                prompt_parts.append(f'User: {message["content"]}')
            elif message["role"] == "assistant":
                prompt_parts.append(f'Assistant: {message["content"]}')
            elif message["role"] == "tool":
                prompt_parts.append(
                    f'Tool [{message["tool_name"]}] output: {message["content"]}'
                )

        prompt_parts.append(f"\nCurrent user request: {user_input}")
        prompt_parts.append("\nAvailable tools:\n")

        for declaration in self.registry.get_declarations():
            prompt_parts.append(json.dumps(declaration, indent=2))

        full_prompt = "\n".join(prompt_parts)

        try:
            response = self.model.generate_content(full_prompt)
            text = response.text.strip()

            data = json.loads(text)

            if data["action"] == "final":
                answer = data["answer"]
                self.memory.add_assistant_message(answer)
                return answer

            if data["action"] == "tool":
                tool_name = data["tool_name"]
                args = data.get("args", {})

                tool_result = self.registry.execute_tool(tool_name, args)
                self.memory.add_tool_message(tool_name, json.dumps(tool_result))

                follow_up_prompt = (
                    full_prompt
                    + f"\nTool execution result:\n{json.dumps(tool_result, indent=2)}"
                    + '\nNow respond ONLY in JSON with format: {"action":"final","answer":"..."}'
                )

                final_response = self.model.generate_content(follow_up_prompt)
                final_text = final_response.text.strip()
                final_data = json.loads(final_text)

                answer = final_data["answer"]
                self.memory.add_assistant_message(answer)
                return answer

            return "Unexpected response format from model."

        except Exception as e:
            return f"Agent error: {str(e)}"
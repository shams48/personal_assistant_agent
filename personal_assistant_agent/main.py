from agent import Agent
from memory_manager import MemoryManager
from tool_registry import ToolRegistry

from tools.calculator_tool import CalculatorTool
from tools.time_tool import TimeTool
from tools.file_reader_tool import FileReaderTool
from tools.text_stats_tool import TextStatsTool


def main() -> None:
    memory = MemoryManager()
    registry = ToolRegistry()

    registry.register(CalculatorTool())
    registry.register(TimeTool())
    registry.register(FileReaderTool())
    registry.register(TextStatsTool())

    agent = Agent(memory, registry)

    print("Personal Assistant Agent")
    print("Type 'exit' to quit.")
    print("Type 'clear' to clear memory.\n")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() == "exit":
            print("Goodbye.")
            break

        if user_input.lower() == "clear":
            memory.clear()
            print("Memory cleared.")
            continue

        answer = agent.run(user_input)
        print(f"Agent: {answer}\n")


if __name__ == "__main__":
    main()
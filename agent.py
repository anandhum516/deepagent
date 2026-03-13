
import os
import sys

from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from rich.console import Console
from rich.panel import Panel

from tools.task_tools import (
    add_task,
    update_task,
    delete_task,
    get_tasks,
    summary_report,
)

load_dotenv()

console = Console()


def create_team_planner_agent():

    base_dir = os.path.dirname(os.path.abspath(__file__))

    # Initialize Gemini model
    model = ChatGoogleGenerativeAI(
        model="gemini-3-flash-preview",
        temperature=0,
        google_api_key="AlzaSyBQElMVKwwqP2-w-FPxFQnpzM0tgQiHJFo"
    )

    tools = [
        add_task,
        update_task,
        delete_task,
        get_tasks,
        summary_report
    ]

    agent = create_deep_agent(
        model=model,
        memory=["./AGENTS.md"],
        skills=["./skills/"],
        tools=tools,
        subagents=[],
        backend=FilesystemBackend(root_dir=base_dir),
    )

    return agent


def main():

    agent = create_team_planner_agent()

    console.print(
        Panel(
            "[bold cyan]Team Planner Deep Agent Started\nType 'exit' to quit[/bold cyan]",
            border_style="cyan"
        )
    )

    while True:

        question = input("\nYou: ")

        if question.lower() in ["exit", "quit"]:
            console.print("[bold red]Agent stopped[/bold red]")
            break

        console.print(
            Panel(
                f"[bold cyan]Request:[/bold cyan] {question}",
                border_style="cyan"
            )
        )

        try:

            result = agent.invoke(
                {"messages": [{"role": "user", "content": question}]}
            )

            answer = result["messages"][-1].content

            console.print(
                Panel(
                    f"[bold green]Response:[/bold green]\n\n{answer}",
                    border_style="green"
                )
            )

        except Exception as e:

            console.print(
                Panel(
                    f"[bold red]Error:[/bold red]\n{str(e)}",
                    border_style="red"
                )
            )

if __name__ == "__main__":
    main()
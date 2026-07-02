#!/usr/bin/env python3
import sys
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.markdown import Markdown
from agent import MongoAgent

load_dotenv()

console = Console()

HELP_TEXT = """
Commands:
  /clear    — Clear conversation history
  /schema   — Refresh and show database schema
  /quit     — Exit
"""


def show_banner():
    console.print(Panel.fit(
        "[bold cyan]MongoDB AI Agent[/bold cyan]\n"
        "[dim]Powered by Ollama + llama3.2[/dim]",
        border_style="cyan"
    ))
    console.print("[dim]Type your question or a command (/help, /clear, /schema, /quit)[/dim]\n")


def main():
    show_banner()

    try:
        console.print("[dim]Connecting to MongoDB and loading schema...[/dim]")
        agent = MongoAgent()
    except Exception as e:
        import traceback
        traceback.print_exc()
        console.print(f"\n[red]Failed to connect to MongoDB:[/red] {e}")
        console.print("[yellow]Make sure MONGODB_URI and MONGODB_DATABASE are set correctly in .env[/yellow]")
        sys.exit(1)

    console.print("[green]Connected.[/green] Schema loaded.\n")

    while True:
        try:
            user_input = Prompt.ask("[bold green]You[/bold green]").strip()
        except (EOFError, KeyboardInterrupt):
            console.print("\n[dim]Goodbye![/dim]")
            break

        if not user_input:
            continue

        if user_input.lower() in ("/quit", "/exit", "exit", "quit"):
            console.print("[dim]Goodbye![/dim]")
            break
        elif user_input.lower() == "/clear":
            agent.clear_history()
            console.print("[dim]Conversation history cleared.[/dim]\n")
            continue
        elif user_input.lower() == "/help":
            console.print(HELP_TEXT)
            continue
        elif user_input.lower() == "/schema":
            agent.refresh_schema()
            import json
            from database import get_schema
            schema = get_schema()
            console.print_json(json.dumps(schema, default=str))
            continue

        try:
            console.print("[dim]Thinking...[/dim]")
            answer = agent.ask(user_input)
            console.print(Panel(Markdown(answer), title="[bold blue]Agent[/bold blue]", border_style="blue"))
            console.print()
        except Exception as e:
            console.print(f"[red]Error:[/red] {e}\n")


if __name__ == "__main__":
    main()

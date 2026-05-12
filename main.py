"""
CLI runner for all agents.
Usage: python main.py [agent]

Available agents:
  sales         Sales & Lead Conversion Agent
  content       Content Repurposing Engine
  support       Customer Support Agent
  appointment   AI Appointment Setter
  operations    Internal Operations Agent
  ghostwriting  Personal Brand / Ghostwriting Agent
  research      Research & Competitive Intelligence Agent
"""

import sys
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.text import Text
from agents import (
    SalesAgent,
    ContentAgent,
    SupportAgent,
    AppointmentAgent,
    OperationsAgent,
    GhostwritingAgent,
    ResearchAgent,
)

console = Console()

AGENTS = {
    "sales": {
        "class": SalesAgent,
        "description": "Sales & Lead Conversion Agent",
        "color": "bold green",
        "hint": "Tip: this agent qualifies leads and books calls. Chat as if you're an inbound lead.",
    },
    "content": {
        "class": ContentAgent,
        "description": "Content Repurposing Engine",
        "color": "bold cyan",
        "hint": "Tip: paste a blog post, transcript, or idea. The agent will generate 50+ assets.",
    },
    "support": {
        "class": SupportAgent,
        "description": "Customer Support Agent",
        "color": "bold blue",
        "hint": "Tip: chat as a customer with an issue. You can inject a knowledge base via code.",
    },
    "appointment": {
        "class": AppointmentAgent,
        "description": "AI Appointment Setter",
        "color": "bold magenta",
        "hint": "Tip: chat as a prospect. The agent will qualify and book you into a slot.",
    },
    "operations": {
        "class": OperationsAgent,
        "description": "Internal Operations Agent",
        "color": "bold yellow",
        "hint": "Tip: ask it to write an SOP, improve a workflow, or answer an internal question.",
    },
    "ghostwriting": {
        "class": GhostwritingAgent,
        "description": "Personal Brand / Ghostwriting Agent",
        "color": "bold red",
        "hint": "Tip: give it a topic or rough idea. It produces LinkedIn posts, tweets, and more.",
    },
    "research": {
        "class": ResearchAgent,
        "description": "Research & Competitive Intelligence Agent",
        "color": "bold white",
        "hint": "Tip: name a company, niche, or topic. It returns a structured analyst report.",
    },
}


def pick_agent() -> str:
    console.print("\n[bold]Available Agents:[/bold]\n")
    for key, meta in AGENTS.items():
        console.print(f"  [{meta['color']}]{key:<15}[/{meta['color']}] {meta['description']}")
    console.print()
    choice = Prompt.ask("Select agent", choices=list(AGENTS.keys()))
    return choice


def run_agent(agent_key: str):
    meta = AGENTS[agent_key]
    agent = meta["class"]()

    console.print(
        Panel(
            f"[{meta['color']}]{meta['description']}[/{meta['color']}]\n\n"
            f"[dim]{meta['hint']}[/dim]\n\n"
            f"[dim]Type 'reset' to clear memory | 'quit' to exit[/dim]",
            title="[bold]Agent Ready[/bold]",
            border_style="dim",
        )
    )

    while True:
        try:
            user_input = Prompt.ask("\n[bold]You[/bold]").strip()
        except (KeyboardInterrupt, EOFError):
            console.print("\n[dim]Exiting.[/dim]")
            break

        if not user_input:
            continue

        if user_input.lower() == "quit":
            console.print("[dim]Goodbye.[/dim]")
            break

        if user_input.lower() == "reset":
            agent.reset()
            console.print("[dim]Memory cleared. Starting fresh.[/dim]")
            continue

        console.print(f"\n[{meta['color']}]Agent[/{meta['color']}]", end=" ")

        try:
            reply = agent.chat(user_input)
            console.print(reply)
        except Exception as e:
            console.print(f"[bold red]Error:[/bold red] {e}")


def main():
    console.print(
        Panel(
            Text("cbmarketing Agent Suite", style="bold", justify="center"),
            subtitle="[dim]7 production-ready Claude agents[/dim]",
        )
    )

    if len(sys.argv) > 1:
        agent_key = sys.argv[1].lower()
        if agent_key not in AGENTS:
            console.print(f"[red]Unknown agent: {agent_key}[/red]")
            console.print(f"Available: {', '.join(AGENTS.keys())}")
            sys.exit(1)
    else:
        agent_key = pick_agent()

    run_agent(agent_key)


if __name__ == "__main__":
    main()

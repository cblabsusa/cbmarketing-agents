import os
from typing import Optional
import anthropic
from dotenv import load_dotenv

load_dotenv()

MODEL = "claude-sonnet-4-6"


class BaseAgent:
    """
    Base class for all agents. Handles conversation memory, prompt caching,
    and the core message loop.
    """

    def __init__(self, system_prompt: str, agent_name: str):
        self.client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
        self.agent_name = agent_name
        self.system_prompt = system_prompt
        self.history: list[dict] = []

    def chat(self, user_message: str) -> str:
        self.history.append({"role": "user", "content": user_message})

        response = self.client.messages.create(
            model=MODEL,
            max_tokens=2048,
            system=[
                {
                    "type": "text",
                    "text": self.system_prompt,
                    # Cache the system prompt — it's large and never changes per session
                    "cache_control": {"type": "ephemeral"},
                }
            ],
            messages=self.history,
        )

        reply = response.content[0].text
        self.history.append({"role": "assistant", "content": reply})
        return reply

    def reset(self):
        self.history = []

    def inject_context(self, key: str, value: str):
        """Inject a named context block into the next user turn."""
        self.history.append({
            "role": "user",
            "content": f"[CONTEXT: {key}]\n{value}\n[/CONTEXT]",
        })
        self.history.append({
            "role": "assistant",
            "content": "Got it. I've noted that context and will use it going forward.",
        })

from anthropic import Anthropic
from config import CLAUDE_API_KEY, CLAUDE_MODEL


class BaseAgent:
    """Basis-Klasse für alle Agenten mit Claude API Integration."""

    def __init__(self, name: str, system_prompt: str):
        self.name = name
        self.system_prompt = system_prompt
        self.client = Anthropic(api_key=CLAUDE_API_KEY)
        self.conversation_history = []

    def call_claude(self, user_message: str) -> str:
        """Ruft Claude API auf mit Conversation History."""
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })

        response = self.client.messages.create(
            model=CLAUDE_MODEL,
            max_tokens=2048,
            system=self.system_prompt,
            messages=self.conversation_history
        )

        assistant_message = response.content[0].text
        self.conversation_history.append({
            "role": "assistant",
            "content": assistant_message
        })

        return assistant_message

    def reset_conversation(self):
        """Setzt die Conversation History zurück."""
        self.conversation_history = []

    def __repr__(self):
        return f"{self.__class__.__name__}(name={self.name})"

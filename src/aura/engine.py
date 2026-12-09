
from dataclasses import dataclass

from aura.providers import LocalDemoProvider


@dataclass(frozen=True)
class AssistantReply:
    text: str
    mode: str = "local-demo"


class ResponseEngine:
    """Manages AURA's current-session conversation history."""

    def __init__(self):
        self.provider = LocalDemoProvider()
        self.history = []

    def respond(self, message: str) -> AssistantReply:
        cleaned = message.strip()

        if not cleaned:
            return AssistantReply("Please enter a message.")

        self.history.append({
            "role": "user",
            "content": cleaned
        })

        response = self.provider.generate_response(
            cleaned,
            self.history
        )

        self.history.append({
            "role": "assistant",
            "content": response
        })

        return AssistantReply(
            text=response,
            mode="local-demo"
        )

    def clear_history(self) -> None:
        self.history.clear()

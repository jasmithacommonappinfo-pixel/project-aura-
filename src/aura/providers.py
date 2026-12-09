
from abc import ABC, abstractmethod


class AIProvider(ABC):
    """Base interface for AURA's AI reasoning providers."""

    @abstractmethod
    def generate_response(self, message: str, history: list) -> str:
        """Generate a response using the conversation history."""
        raise NotImplementedError


class LocalDemoProvider(AIProvider):
    """Temporary provider with basic session context."""

    def generate_response(self, message: str, history: list) -> str:
        cleaned = message.strip()

        if not cleaned:
            return "Please enter a message."

        if len(history) <= 1:
            return (
                f"I received your message: {cleaned}\n\n"
                "I'll keep track of our conversation during this session."
            )

        previous_message = history[-2]["content"]

        return (
            f"I received your message: {cleaned}\n\n"
            f"Our previous message was: {previous_message}\n\n"
            "I'm using the conversation history stored in this session."
        )

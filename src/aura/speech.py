
import pyttsx3


class SpeechEngine:
    """Handles AURA's local text-to-speech output."""

    def __init__(self):
        self.engine = pyttsx3.init()
        self.rate = 175
        self.volume = 0.9
        self.enabled = True

        self.engine.setProperty("rate", self.rate)
        self.engine.setProperty("volume", self.volume)

    def speak(self, text: str) -> None:
        cleaned = text.strip()

        if not cleaned or not self.enabled:
            return

        self.engine.say(cleaned)
        self.engine.runAndWait()

    def toggle_voice(self) -> bool:
        self.enabled = not self.enabled
        return self.enabled

    def set_rate(self, rate: int) -> None:
        self.rate = max(100, min(250, rate))
        self.engine.setProperty("rate", self.rate)

    def stop(self) -> None:
        self.engine.stop()

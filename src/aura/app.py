
import tkinter as tk
from tkinter import ttk
from datetime import datetime
import threading
import time
import json

import sounddevice as sd
from vosk import Model, KaldiRecognizer

from aura.engine import ResponseEngine
from aura.speech import SpeechEngine


# -----------------------------
# SETTINGS
# -----------------------------

SAMPLE_RATE = 16000
RECORD_SECONDS = 5
MICROPHONE_DEVICE = 1
MODEL_PATH = "models/vosk-model-small-en-us-0.15"


# -----------------------------
# AURA APPLICATION
# -----------------------------

class AuraApp:

    def __init__(self, root):

        self.root = root
        self.root.title("AURA | Desktop Assistant")
        self.root.geometry("1000x720")
        self.root.minsize(760, 600)
        self.root.configure(bg="#101827")

        self.engine = ResponseEngine()
        self.speech = SpeechEngine()

        self.microphone_enabled = True
        self.is_recording = False
        self.is_speaking = False

        # Load speech recognition model
        try:
            self.vosk_model = Model(MODEL_PATH)
            self.model_ready = True
            self.initial_status = "Ready · Local speech recognition"

        except Exception as error:
            self.vosk_model = None
            self.model_ready = False
            self.initial_status = "Speech recognition model unavailable"
            print("Vosk model error:", error)

        self.build_interface()

        self.add_message(
            "AURA",
            "Welcome. AURA is ready. Type a message or use Speak."
        )

        self.add_message("AURA", self.initial_status)

    # -----------------------------
    # INTERFACE
    # -----------------------------

    def build_interface(self):

        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_rowconfigure(2, weight=1)

        # Header
        header = tk.Frame(
            self.root,
            bg="#101827",
            padx=20,
            pady=12
        )
        header.grid(row=0, column=0, sticky="ew")

        tk.Label(
            header,
            text="AURA",
            font=("Segoe UI", 24, "bold"),
            fg="#f1f5f9",
            bg="#101827"
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Artificial Understanding & Response Assistant",
            font=("Segoe UI", 10),
            fg="#94a3b8",
            bg="#101827"
        ).pack(anchor="w")

        # Status
        self.status_label = tk.Label(
            self.root,
            text=self.initial_status,
            font=("Segoe UI", 10),
            fg="#93c5fd",
            bg="#101827",
            padx=20,
            pady=5
        )
        self.status_label.grid(row=1, column=0, sticky="w")

        # Chat area
        chat_frame = tk.Frame(
            self.root,
            bg="#172338",
            padx=12,
            pady=10
        )
        chat_frame.grid(
            row=2,
            column=0,
            sticky="nsew",
            padx=15,
            pady=8
        )

        chat_frame.grid_rowconfigure(0, weight=1)
        chat_frame.grid_columnconfigure(0, weight=1)

        self.chat_display = tk.Text(
            chat_frame,
            bg="#172338",
            fg="#e2e8f0",
            font=("Segoe UI", 11),
            wrap="word",
            relief="flat",
            padx=10,
            pady=10,
            state="disabled"
        )
        self.chat_display.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        scrollbar = ttk.Scrollbar(
            chat_frame,
            orient="vertical",
            command=self.chat_display.yview
        )
        scrollbar.grid(row=0, column=1, sticky="ns")

        self.chat_display.configure(
            yscrollcommand=scrollbar.set
        )

        self.chat_display.tag_configure(
            "speaker",
            foreground="#60a5fa",
            font=("Segoe UI", 10, "bold")
        )

        self.chat_display.tag_configure(
            "message",
            foreground="#e2e8f0",
            font=("Segoe UI", 11),
            spacing3=12
        )

        self.chat_display.tag_configure(
            "time",
            foreground="#94a3b8",
            font=("Segoe UI", 9)
        )

        # Input area
        input_frame = tk.Frame(
            self.root,
            bg="#101827",
            padx=15,
            pady=8
        )
        input_frame.grid(row=3, column=0, sticky="ew")
        input_frame.grid_columnconfigure(0, weight=1)

        self.message_entry = tk.Entry(
            input_frame,
            bg="#1e293b",
            fg="#f8fafc",
            insertbackground="white",
            font=("Segoe UI", 11),
            relief="flat"
        )
        self.message_entry.grid(
            row=0,
            column=0,
            sticky="ew",
            ipady=10,
            padx=(0, 8)
        )

        self.message_entry.bind(
            "<Return>",
            lambda event: self.send_message()
        )

        self.send_button = tk.Button(
            input_frame,
            text="Send",
            command=self.send_message,
            bg="#2563eb",
            fg="white",
            relief="flat",
            padx=18,
            pady=8
        )
        self.send_button.grid(row=0, column=1, padx=4)

        self.record_button = tk.Button(
            input_frame,
            text="Speak (5s)",
            command=self.record_audio,
            bg="#334155",
            fg="white",
            relief="flat",
            padx=15,
            pady=8
        )
        self.record_button.grid(row=0, column=2, padx=4)

        # Controls
        controls = tk.LabelFrame(
            self.root,
            text="AURA Controls",
            bg="#101827",
            fg="#93c5fd",
            font=("Segoe UI", 10, "bold"),
            padx=12,
            pady=10
        )
        controls.grid(
            row=4,
            column=0,
            sticky="ew",
            padx=15,
            pady=(2, 8)
        )

        controls.grid_columnconfigure(3, weight=1)

        # Clear conversation
        self.clear_button = tk.Button(
            controls,
            text="Clear Conversation",
            command=self.clear_conversation,
            bg="#334155",
            fg="white",
            relief="flat",
            padx=12,
            pady=7
        )
        self.clear_button.grid(row=0, column=0, padx=5)

        # Mute AURA voice
        self.voice_button = tk.Button(
            controls,
            text="Mute Voice",
            command=self.toggle_voice,
            bg="#334155",
            fg="white",
            relief="flat",
            padx=12,
            pady=7
        )
        self.voice_button.grid(row=0, column=1, padx=5)

        # Microphone control
        self.mic_button = tk.Button(
            controls,
            text="Microphone On",
            command=self.toggle_microphone,
            bg="#166534",
            fg="white",
            relief="flat",
            padx=12,
            pady=7
        )
        self.mic_button.grid(row=0, column=2, padx=5)

        # Speaking speed
        speed_frame = tk.Frame(
            controls,
            bg="#101827"
        )
        speed_frame.grid(
            row=0,
            column=3,
            sticky="e",
            padx=8
        )

        tk.Label(
            speed_frame,
            text="Speaking speed",
            bg="#101827",
            fg="#cbd5e1"
        ).pack(side="left", padx=5)

        self.speed_slider = tk.Scale(
            speed_frame,
            from_=100,
            to=250,
            orient="horizontal",
            command=self.change_speed,
            bg="#101827",
            fg="white",
            highlightthickness=0,
            troughcolor="#334155",
            length=150
        )
        self.speed_slider.set(175)
        self.speed_slider.pack(side="left")

        # Footer
        footer = tk.Label(
            self.root,
            text="Local speech recognition · Local voice output · Session conversation history",
            bg="#101827",
            fg="#64748b",
            font=("Segoe UI", 9),
            pady=5
        )
        footer.grid(row=5, column=0, sticky="ew")

    # -----------------------------
    # CHAT
    # -----------------------------

    def add_message(self, speaker, message):

        current_time = datetime.now().strftime("%I:%M")

        self.chat_display.configure(state="normal")

        self.chat_display.insert(
            "end",
            f"{speaker}  ",
            "speaker"
        )

        self.chat_display.insert(
            "end",
            f"{current_time}\n",
            "time"
        )

        self.chat_display.insert(
            "end",
            f"{message}\n\n",
            "message"
        )

        self.chat_display.configure(state="disabled")
        self.chat_display.see("end")

    def send_message(self):

        message = self.message_entry.get().strip()

        if not message:
            return

        self.message_entry.delete(0, "end")
        self.process_message(message)

    def process_message(self, message):

        self.add_message("You", message)

        reply = self.engine.respond(message)

        self.add_message("AURA", reply.text)

        if self.speech.enabled:
            threading.Thread(
                target=self.speak_response,
                args=(reply.text,),
                daemon=True
            ).start()

    # -----------------------------
    # VOICE OUTPUT
    # -----------------------------

    def speak_response(self, message):

        if not self.speech.enabled:
            return

        self.is_speaking = True

        self.root.after(
            0,
            lambda: self.status_label.config(
                text="Speaking · AURA voice output"
            )
        )

        try:
            self.speech.speak(message)

        except Exception as error:
            print("Speech error:", error)

        finally:
            self.is_speaking = False

            self.root.after(
                0,
                lambda: self.status_label.config(
                    text="Ready · Local speech recognition"
                )
            )

    def toggle_voice(self):

        enabled = self.speech.toggle_voice()

        if enabled:
            self.voice_button.config(text="Mute Voice")
            self.add_message("AURA", "Voice output enabled.")

        else:
            self.voice_button.config(text="Unmute Voice")
            self.speech.stop()
            self.add_message("AURA", "Voice output muted.")

    def change_speed(self, value):

        self.speech.set_rate(int(float(value)))

    # -----------------------------
    # MICROPHONE
    # -----------------------------

    def toggle_microphone(self):

        self.microphone_enabled = not self.microphone_enabled

        if self.microphone_enabled:

            self.mic_button.config(
                text="Microphone On",
                bg="#166534"
            )

            self.record_button.config(state="normal")

            self.add_message(
                "AURA",
                "Microphone enabled. You can use Speak (5s)."
            )

        else:

            self.mic_button.config(
                text="Microphone Off",
                bg="#991b1b"
            )

            self.record_button.config(state="disabled")

            self.add_message(
                "AURA",
                "Microphone disabled. No new recordings will be started."
            )

    def record_audio(self):

        if not self.microphone_enabled:
            self.add_message(
                "AURA",
                "The microphone is currently turned off."
            )
            return

        if not self.model_ready:
            self.add_message(
                "AURA",
                "Speech recognition model is not available."
            )
            return

        if self.is_recording:
            return

        self.is_recording = True

        self.record_button.config(state="disabled")

        self.status_label.config(
            text="Listening · Please speak now"
        )

        self.add_message(
            "AURA",
            "I'm listening. Please speak now."
        )

        threading.Thread(
            target=self.record_audio_worker,
            daemon=True
        ).start()

    def record_audio_worker(self):

        chunks = []

        def audio_callback(indata, frames, timing, status):

            if self.microphone_enabled:
                chunks.append(bytes(indata))

        try:

            with sd.RawInputStream(
                samplerate=SAMPLE_RATE,
                channels=1,
                dtype="int16",
                device=MICROPHONE_DEVICE,
                callback=audio_callback
            ):
                time.sleep(RECORD_SECONDS)

            if not self.microphone_enabled:
                self.root.after(
                    0,
                    lambda: self.finish_recording(
                        None,
                        "Microphone was turned off."
                    )
                )
                return

            recognizer = KaldiRecognizer(
                self.vosk_model,
                SAMPLE_RATE
            )

            for chunk in chunks:
                recognizer.AcceptWaveform(chunk)

            result = json.loads(recognizer.FinalResult())
            recognized_text = result.get("text", "").strip()

            self.root.after(
                0,
                lambda: self.finish_recording(
                    recognized_text,
                    None
                )
            )

        except Exception as error:

            self.root.after(
                0,
                lambda: self.finish_recording(
                    None,
                    str(error)
                )
            )

    def finish_recording(self, recognized_text, error):

        self.is_recording = False

        if self.microphone_enabled:
            self.record_button.config(state="normal")
        else:
            self.record_button.config(state="disabled")

        self.status_label.config(
            text="Ready · Local speech recognition"
        )

        if error:

            self.add_message("AURA", error)

        elif recognized_text:

            self.process_message(recognized_text)

        else:

            self.add_message(
                "AURA",
                "I couldn't recognize any speech. Please try again."
            )

    # -----------------------------
    # CONVERSATION MANAGEMENT
    # -----------------------------

    def clear_conversation(self):

        self.engine.clear_history()

        self.chat_display.configure(state="normal")
        self.chat_display.delete("1.0", "end")
        self.chat_display.configure(state="disabled")

        self.add_message(
            "AURA",
            "Conversation history cleared."
        )


# -----------------------------
# APPLICATION ENTRY POINT
# -----------------------------

def main():

    root = tk.Tk()
    app = AuraApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()

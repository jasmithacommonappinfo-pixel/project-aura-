import json
import sounddevice as sd
from vosk import Model, KaldiRecognizer

SAMPLE_RATE = 16000
DURATION = 5
DEVICE_INDEX = 1

print("Loading AURA speech model...")
model = Model("models/vosk-model-small-en-us-0.15")
recognizer = KaldiRecognizer(model, SAMPLE_RATE)

audio_chunks = []

def audio_callback(indata, frames, timing, status):
    if status:
        print("Audio status:", status)
    audio_chunks.append(bytes(indata))

print("Speak a sentence when recording begins.")

with sd.RawInputStream(
    samplerate=SAMPLE_RATE,
    blocksize=8000,
    device=DEVICE_INDEX,
    channels=1,
    dtype="int16",
    callback=audio_callback
):
    sd.sleep(DURATION * 1000)

print("Processing audio locally...")
audio_data = b"".join(audio_chunks)
recognizer.AcceptWaveform(audio_data)

result = json.loads(recognizer.FinalResult())
print("AURA heard:", result.get("text", ""))

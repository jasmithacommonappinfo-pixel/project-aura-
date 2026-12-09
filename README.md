# Project AURA
### Artificial Understanding & Response Assistant

AURA is an independent software development project focused on building a desktop-based AI voice assistant using Python.

I started this project to explore how voice recognition, speech output, and AI systems can work together in one application. Rather than relying entirely on external services, I wanted to experiment with a hybrid architecture that combines local processing with the possibility of cloud-based AI.

## What AURA Can Do

The current version includes:

- **Desktop Interface:** A simple interface built with Tkinter where users can type messages and interact with AURA.
- **Voice Recognition:** Uses Vosk to recognize spoken input locally.
- **Voice Responses:** Uses pyttsx3 to have AURA respond aloud.
- **Microphone Controls:** Allows users to turn microphone input on and off.
- **Voice Settings:** Includes mute controls and an option to adjust speaking speed.
- **Conversation History:** Keeps track of messages during the current session.

## Tools and Technologies

- Python
- Tkinter
- Vosk
- pyttsx3
- SoundDevice
- Git and GitHub

## How the Project Works

I organized AURA into separate components so that each part has its own responsibility.

1. **User Input:** Users can communicate through typed messages or voice.
2. **Speech Recognition:** Vosk converts spoken input into text.
3. **Response Engine:** Processes messages and maintains the conversation history.
4. **Voice Output:** AURA displays its response and can read it aloud.

The project currently uses a local demonstration response provider. Connecting an AI model for more natural, context-aware responses is one of the next stages.

## Project Structure

```text
project-aura/
├── docs/
├── src/
│   └── aura/
│       ├── app.py
│       ├── engine.py
│       ├── providers.py
│       ├── speech.py
│       └── __main__.py
├── tests/
├── .gitignore
├── pyproject.toml
└── README.md
```

## What I Want to Explore Next

AURA is still a work in progress, and there are several areas I want to develop further:

- Improving how AURA understands and responds to messages.
- Connecting a cloud-based AI model.
- Making speech recognition more reliable.
- Exploring how the assistant handles interruptions.
- Measuring response time and speech recognition accuracy.
- Comparing the advantages and limitations of local and cloud-based processing.

I also plan to document the development process and use actual testing results to understand where the architecture can be improved.

## Current Status

AURA is an early working prototype. Its desktop interface, local speech recognition, voice output, and basic conversation history have been implemented. More advanced AI reasoning and research benchmarking are still in development.

## Author

Independent software development project.
## Running AURA Locally

1. Clone this repository.
2. Install Python and the required dependencies.
3. Set up the Vosk speech recognition model.
4. Run the application from the project directory.

```powershell
python -m aura
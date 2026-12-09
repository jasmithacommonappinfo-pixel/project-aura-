# Project AURA

AURA is a desktop voice-assistant research prototype built in stages.

## Compatibility

- Python 3.15 (uses only the Python standard library in this starter)
- Windows 10/11
- Tkinter desktop interface

This starter intentionally avoids third-party packages so the first setup does not depend on whether audio/AI packages publish Python 3.15 wheels.

## 1. Open the correct folder

Extract this ZIP. In VS Code, use **File → Open Folder** and select the `AURA_Python315` folder (the folder containing `pyproject.toml`).

Open **Terminal → New Terminal**. The prompt should end in `AURA_Python315`, not `tests`.

Check:

```powershell
pwd
dir
py -0p
```

## 2. Create the virtual environment

```powershell
py -3.15 -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run these as two separate commands:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```

You should then see `(.venv)` at the start of the terminal prompt.

No `pip install` command is needed for this starter.

## 3. Run AURA

```powershell
py -3.15 -m aura
```

You should see the AURA desktop window. Type a message and press Enter or click Send. The starter uses a clearly labeled local placeholder response; it is not connected to an online AI model or microphone yet.

## 4. Run the tests

From the project root:

```powershell
py -3.15 -m unittest discover -s tests -v
```

## Current scope

Included:
- Desktop chat window
- Message history in the current session
- Local placeholder response engine
- Basic unit tests
- Clean package structure

Not yet included:
- Microphone capture
- Speech-to-text
- Cloud AI connection
- Text-to-speech
- Persistent conversation storage
- Research benchmarking

We will add each feature only after choosing compatible dependencies and testing it independently.

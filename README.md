# J.A.R.V.I.S Voice Assistant

A Windows-focused Python voice assistant that listens for spoken commands and responds with speech. It uses the system's SAPI5 text-to-speech engine and Google speech recognition through the `SpeechRecognition` library.

## Features

- Announces the current time and greets you based on the time of day.
- Opens Google Chrome or Microsoft Edge from their configured Windows paths.
- Looks up short Wikipedia summaries.
- Plays YouTube videos through `pywhatkit`.
- Opens Google Search and Google News in your browser.
- Types dictated text and manages the active window with keyboard shortcuts.
- Tells a random joke.

## Requirements

- Windows with SAPI5 text-to-speech support.
- Python 3.
- A working microphone and internet connection.
- Google Chrome and/or Microsoft Edge installed in the paths configured in the script if you want to launch them by voice.

## Setup

Open PowerShell or Command Prompt in this folder, then install the Python packages:

```powershell
python -m pip install pyttsx3 SpeechRecognition PyAudio wikipedia pywhatkit pyautogui pyjokes
```

Run the assistant:

```powershell
python ".\J.A.R.V.I.S voice assistance.py"
```

The prebuilt Windows executable is in `dist/`. The `build/` folder contains PyInstaller build artifacts.

## Example commands

- "What time is it?"
- "Open Google Chrome"
- "Wikipedia Albert Einstein"
- "Play [video or song]"
- "Search for Python programming"
- "News"
- "Type" and then dictate text; say "exit typing" to stop typing.
- "Minimize the window", "maximize the window", or "close the window"
- "Tell me a joke"
- "Exit"

## Privacy and permissions

The assistant listens through your microphone. Speech is recognized using `recognize_google`, which requires an internet connection and sends audio to Google's speech-recognition service. Commands such as typing or closing a window control the active desktop window, so use them only when you intend to.

## License

See [Custom License.txt](./Custom%20License.txt) for the applicable terms. It permits personal or non-commercial educational use; commercial use requires prior written permission, and redistribution is prohibited by the license.

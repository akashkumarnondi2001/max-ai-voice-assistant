# 🎙️ MAX — AI Desktop Voice & Chat Assistant (GUI & CLI)

**MAX** is a dual-mode personal AI assistant built in **Python** that combines **OpenAI (`gpt-4o-mini`)** conversational intelligence with **Speech-to-Text (`SpeechRecognition`)**, **Text-to-Speech (`pyttsx3`)**, and **YouTube media automation (`pywhatkit`)**. Users can interact via a dark-themed **Tkinter desktop GUI** or a hands-free **wake-word CLI**.

---

### ✨ Key Features

* **Dual Interaction Modes:**
  * **Desktop GUI (`max_gui.py`):** Dark-mode Tkinter chat interface supporting both typed queries (`Enter` key or `Send` button) and one-click voice input (`Speak` button).
  * **Wake-Word CLI (`max_cli.py`):** Hands-free terminal assistant with ambient noise calibration that listens continuously for the wake word **`"max"`**.
* **OpenAI LLM Integration:** Connects to the OpenAI Chat Completions API (`gpt-4o-mini`) with secure environment variable key management (`OPENAI_API_KEY`).
* **Voice Input & Spoken Responses:** Converts microphone speech to text via Google Speech Recognition and reads responses aloud using `pyttsx3`.
* **YouTube Media Playback:** Detects `"play <song/video>"` commands in either voice or text mode and launches playback automatically via `pywhatkit`.

---

### 📂 Project Structure

```text
├── max_gui.py       # Tkinter dark-mode GUI assistant (voice + text chat)
├── max_cli.py       # Hands-free wake-word ("max") terminal voice assistant
└── README.md        # Documentation and setup guide
```

---

### 🛠️ Tech Stack

* **Language:** Python 3.8+
* **AI & HTTP:** OpenAI REST API (`gpt-4o-mini`), `requests`, `os`
* **Speech & Audio:** `SpeechRecognition`, `PyAudio`, `pyttsx3`
* **Desktop GUI & Automation:** `Tkinter`, `pywhatkit`

---

### 🚀 Getting Started

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd max-ai-voice-assistant
   ```
2. **Install dependencies:**
   ```bash
   pip install requests SpeechRecognition pyttsx3 pywhatkit pyaudio
   ```
3. **Set your OpenAI API key as an environment variable:**
   * **Windows (PowerShell):**
     ```powershell
     \$env:OPENAI_API_KEY="your-api-key-here"
     ```
   * **macOS / Linux:**
     ```bash
     export OPENAI_API_KEY="your-api-key-here"
     ```
4. **Run MAX in your preferred mode:**
   * **Launch Desktop GUI:**
     ```bash
     python max_gui.py
     ```
   * **Launch Wake-Word CLI (say `"max ..."` to activate):**
     ```bash
     python max_cli.py
     ```

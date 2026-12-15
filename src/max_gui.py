import os
import requests
import speech_recognition as sr
import pyttsx3
import pywhatkit
from tkinter import *

# Load API key securely from environment variables
API_KEY = os.getenv("OPENAI_API_KEY")
ENDPOINT = "https://openai.com"

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {API_KEY}",
}

# Initialize Text-to-Speech engine
engine = pyttsx3.init()
voices = engine.getProperty('voices')
if len(voices) > 1:
    engine.setProperty('voice', voices[1].id)


def talk(text):
    engine.say(text)
    engine.runAndWait()


def ask_openai(prompt):
    if not API_KEY:
        return "Error: OPENAI_API_KEY environment variable is not set."

    data = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "system", "content": "You are MAX, a helpful and concise desktop voice assistant."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7,
        "max_tokens": 500,
    }

    try:
        response = requests.post(ENDPOINT, json=data, headers=headers, timeout=15)
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"].strip()
    except requests.exceptions.RequestException as e:
        return f"API Error: {e}"


# GUI Setup
root = Tk()
root.title("MAX - AI Assistant")

BG_GRAY = "#ABB2B9"
BG_COLOR = "#17202A"
TEXT_COLOR = "#EAECEE"
FONT = "Helvetica 14"
FONT_BOLD = "Helvetica 13 bold"


def send_text(event=None):
    search = e.get().strip()
    if not search:
        return

    txt.insert(END, f"\n\nYou -> {search}")
    e.delete(0, END)
    root.update()

    if "play" in search.lower():
        song = search.lower().replace("play", "", 1).strip()
        txt.insert(END, f"\nMAX -> Playing {song}")
        pywhatkit.playonyt(song)
        talk(f"Playing {song}")
    else:
        result = ask_openai(search)
        txt.insert(END, f"\nMAX -> {result}")
        # Uncomment the line below if you want MAX to read typed responses aloud too
        # talk(result)

    txt.see(END)


def listen_voice():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        txt.insert(END, "\n\n[Listening...]")
        root.update()
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio)
        txt.insert(END, f"\nYou -> {text}")
        root.update()

        if "play" in text.lower():
            song = text.lower().replace("play", "", 1).strip()
            txt.insert(END, f"\nMAX -> Playing {song}")
            talk(f"Playing {song}")
            pywhatkit.playonyt(song)
        else:
            result = ask_openai(text)
            txt.insert(END, f"\nMAX -> {result}")
            talk(result)

    except sr.UnknownValueError:
        txt.insert(END, "\nMAX -> Sorry, I couldn't understand that.")
    except sr.RequestError:
        txt.insert(END, "\nMAX -> Speech recognition service is unavailable.")

    txt.see(END)


# Layout
label1 = Label(root, bg=BG_COLOR, fg=TEXT_COLOR, text="MAX", font=FONT_BOLD, pady=10, width=20, height=1)
label1.grid(row=0, columnspan=2)

txt = Text(root, bg=BG_COLOR, fg=TEXT_COLOR, font=FONT, width=70, wrap=WORD)
txt.grid(row=1, column=0, columnspan=2)

scrollbar = Scrollbar(txt)
scrollbar.place(relheight=1, relx=1)

e = Entry(root, bg="#2C3E50", fg=TEXT_COLOR, font=FONT, width=60)
e.grid(row=2, column=0)
e.bind("<Return>", send_text)  # Allows pressing Enter to send

send_btn = Button(root, text="Send", font=FONT_BOLD, bg=BG_GRAY, command=send_text)
send_btn.grid(row=2, column=1)

mic_btn = Button(root, text="Speak", font=FONT_BOLD, bg=BG_GRAY, command=listen_voice)
mic_btn.grid(row=3, column=0, columnspan=2, pady=5)

root.mainloop()
import os
import requests
import speech_recognition as sr
import pyttsx3
import pywhatkit

# Load API key securely from environment variables
API_KEY = os.getenv("OPENAI_API_KEY")
ENDPOINT = "https://openai.com"

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {API_KEY}",
}

# Initialize TTS engine once outside the loop for better performance
engine = pyttsx3.init()
voices = engine.getProperty('voices')
if len(voices) > 1:
    engine.setProperty('voice', voices[1].id)

r = sr.Recognizer()


def talk(text):
    engine.say(text)
    engine.runAndWait()


def ask_openai(prompt):
    if not API_KEY:
        return "Error: OPENAI_API_KEY environment variable is not set."

    data = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "system", "content": "You are MAX, a helpful and concise voice assistant."},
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


if __name__ == "__main__":
    if not API_KEY:
        print("WARNING: OPENAI_API_KEY is not set. Please set it in your environment variables.")

    while True:
        with sr.Microphone() as source:
            print("\nSay 'max' to activate...")
            r.adjust_for_ambient_noise(source, duration=0.5)
            audio = r.listen(source)
            print("Processing...")

        try:
            text = r.recognize_google(audio).lower()
            print(f"Heard: {text}")

            if "max" in text:
                print("Activated.")
                search = text.replace("max", "", 1).strip()

                if not search:
                    talk("Yes? How can I help?")
                    continue

                if "play" in search:
                    song = search.replace("play", "", 1).strip()
                    print(f"MAX: Playing {song}")
                    talk(f"Playing {song}")
                    pywhatkit.playonyt(song)
                else:
                    print(f"User: {search}")
                    result = ask_openai(search)
                    print(f"MAX: {result}")
                    talk(result)
            else:
                print("Wake word 'max' not detected.")

        except sr.UnknownValueError:
            print("Sorry, I did not catch that.")
        except sr.RequestError:
            print("Speech recognition service error.")
        except KeyboardInterrupt:
            print("\nShutting down MAX. Goodbye!")
            break
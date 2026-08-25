import tkinter as tk
from tkinter import scrolledtext
import threading
import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import urllib.parse
import subprocess

engine = pyttsx3.init()

def speak(text):
    output.insert(tk.END, "Assistant: " + text + "\n")
    output.see(tk.END)
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()

    status.config(text="Listening...")

    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=1)

        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)
        except sr.WaitTimeoutError:
            status.config(text="Ready")
            speak("I did not hear anything.")
            return ""

    try:
        status.config(text="Recognizing...")
        command = recognizer.recognize_google(audio)

        output.insert(tk.END, "You: " + command + "\n")
        output.see(tk.END)

        status.config(text="Ready")
        return command.lower()

    except sr.UnknownValueError:
        status.config(text="Ready")
        speak("Sorry, I could not understand you.")
        return ""

    except sr.RequestError:
        status.config(text="Ready")
        speak("Speech recognition is not available right now.")
        return ""

def tell_time():
    current_time = datetime.datetime.now().strftime("%I:%M %p")
    speak("The current time is " + current_time)

def open_website(url, name):
    speak("Opening " + name)
    webbrowser.open(url)

def search_web(command):
    query = command.replace("search", "").strip()

    if query:
        speak("Searching for " + query)

        search_url = (
            "https://www.google.com/search?q="
            + urllib.parse.quote(query)
        )

        webbrowser.open(search_url)
    else:
        speak("What would you like me to search for?")

def open_application(application):
    try:
        if application == "calculator":
            subprocess.Popen("calc.exe")
            speak("Opening Calculator")

        elif application == "notepad":
            subprocess.Popen("notepad.exe")
            speak("Opening Notepad")

        elif application == "paint":
            subprocess.Popen("mspaint.exe")
            speak("Opening Paint")

        elif application == "command prompt":
            subprocess.Popen("cmd.exe")
            speak("Opening Command Prompt")

    except Exception:
        speak("Sorry, I could not open the application.")

def process_command(command):

    if "hello" in command or "hi" in command:
        speak("Hello! How can I help you?")

    elif "time" in command:
        tell_time()

    elif "open google" in command:
        open_website("https://www.google.com", "Google")

    elif "open youtube" in command:
        open_website("https://www.youtube.com", "YouTube")

    elif "open wikipedia" in command:
        open_website("https://www.wikipedia.org", "Wikipedia")

    elif "open instagram" in command:
        open_website("https://www.instagram.com", "Instagram")

    elif "open facebook" in command:
        open_website("https://www.facebook.com", "Facebook")

    elif "open calculator" in command:
        open_application("calculator")

    elif "open notepad" in command:
        open_application("notepad")

    elif "open paint" in command:
        open_application("paint")

    elif "open command prompt" in command:
        open_application("command prompt")

    elif command.startswith("search"):
        search_web(command)

    elif "stop" in command or "exit" in command or "quit" in command:
        speak("Goodbye! Have a nice day.")
        window.destroy()
        return False

    else:
        speak("Sorry, I don't understand that command.")

    return True

def start_listening():
    def run():
        command = listen()

        if command:
            process_command(command)

    threading.Thread(target=run, daemon=True).start()

def clear_output():
    output.delete("1.0", tk.END)

window = tk.Tk()
window.title("Personal Voice Assistant")
window.geometry("700x600")

title = tk.Label(
    window,
    text="🤖 Personal Voice Assistant",
    font=("Arial", 24, "bold")
)
title.pack(pady=20)

status = tk.Label(
    window,
    text="Ready",
    font=("Arial", 14)
)
status.pack(pady=5)

output = scrolledtext.ScrolledText(
    window,
    width=70,
    height=20,
    font=("Arial", 12)
)
output.pack(padx=20, pady=20)

listen_button = tk.Button(
    window,
    text="🎤 Start Listening",
    font=("Arial", 14, "bold"),
    command=start_listening
)
listen_button.pack(pady=10)

clear_button = tk.Button(
    window,
    text="Clear",
    font=("Arial", 12),
    command=clear_output
)
clear_button.pack(pady=5)

exit_button = tk.Button(
    window,
    text="Exit",
    font=("Arial", 12),
    command=window.destroy
)
exit_button.pack(pady=5)

window.mainloop()
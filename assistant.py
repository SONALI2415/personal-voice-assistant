import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import urllib.parse
import subprocess

engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("\nListening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)

        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)
        except sr.WaitTimeoutError:
            print("No speech detected.")
            return ""

    try:
        print("Recognizing...")
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        return command.lower()

    except sr.UnknownValueError:
        speak("Sorry, I could not understand you.")
        return ""

    except sr.RequestError:
        speak("Sorry, speech recognition is not available right now.")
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
        search_url = "https://www.google.com/search?q=" + urllib.parse.quote(query)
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

        else:
            speak("I don't know how to open that application.")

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
        return False

    else:
        speak("Sorry, I don't understand that command.")

    return True

def main():
    speak("Hello! I am your personal voice assistant.")
    speak("I am ready for your command.")

    running = True

    while running:
        command = listen()

        if command:
            running = process_command(command)

if __name__ == "__main__":
    main()
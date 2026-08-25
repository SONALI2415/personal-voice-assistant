# Personal Voice Assistant

## Project Overview

Personal Voice Assistant is a beginner-friendly Python project that allows users to interact with their computer using voice commands.

The assistant listens to the user's voice, converts the speech into text, understands the command, performs the required action, and responds using voice.

## Features

- Voice input using a microphone
- Speech-to-text conversion
- Text-to-speech response
- Tells the current time
- Opens Google
- Opens YouTube
- Opens Wikipedia
- Opens Instagram
- Opens Facebook
- Searches the web
- Opens Calculator
- Opens Notepad
- Opens Paint
- Opens Command Prompt
- Simple graphical user interface
- Basic error handling

## Technologies Used

- Python
- SpeechRecognition
- PyAudio
- pyttsx3
- Tkinter
- Webbrowser
- Subprocess

## Project Structure

PersonalVoiceAssistant/
│
├── assistant.py
├── gui.py
├── requirements.txt
└── README.md

## Installation

### Step 1: Install Python

Make sure Python is installed on your computer.

Check the Python version using:

python --version

### Step 2: Install Required Libraries

Open the VS Code terminal and run:

pip install -r requirements.txt

### Step 3: Run the Voice Assistant

To run the basic voice assistant:

python assistant.py

### Step 4: Run the GUI Version

To run the graphical version:

python gui.py

## Example Commands

You can say:

- "Hello"
- "What is the time?"
- "Open Google"
- "Open YouTube"
- "Open Wikipedia"
- "Open Instagram"
- "Open Facebook"
- "Search Python programming"
- "Open Calculator"
- "Open Notepad"
- "Open Paint"
- "Open Command Prompt"
- "Stop"

## How It Works

The project works in four main stages:

### 1. Speech Input

The microphone captures the user's voice.

### 2. Speech Recognition

The SpeechRecognition library converts the voice into text.

### 3. Command Processing

Python checks the command and decides which action should be performed.

### 4. Response

The assistant performs the action and uses pyttsx3 to speak the response.

## Future Improvements

Some possible future improvements are:

- Add more voice commands
- Add weather information
- Add reminders
- Add a wake word such as "Hey Assistant"
- Add AI-based conversation
- Improve the graphical interface
- Add support for multiple languages

## Learning Outcomes

Through this project, I learned:

- Python programming
- Functions and conditional statements
- Working with Python libraries
- Speech recognition
- Text-to-speech
- GUI development using Tkinter
- Basic automation
- Error handling

## Author

**Sonali**  

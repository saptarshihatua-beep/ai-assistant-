import pyttsx3
import speech_recognition as sr
import webbrowser
import os
import datetime
import pyautogui

# Voice Engine
engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def take_command():
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("Listening...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = recognizer.listen(source)

        command = recognizer.recognize_google(audio)
        command = command.lower()

        print("Detected:", command)
        return command

    except Exception as e:
        print("Error:", e)
        return ""

speak("Hello. I am Jarvis, your personal assistant.")

while True:
    command = take_command()

    # Open Google
    if "google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google")

    # Open YouTube
    elif "youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube")

    # Close Chrome Browser
    elif ("close" in command and "browser" in command) or \
         ("close" in command and "chrome" in command) or \
         ("stop" in command and "browser" in command) or \
         ("stop" in command and "chrome" in command) or \
         ("stop" in command and "google" in command):


        os.system("taskkill /F /IM chrome.exe")
        speak("Closing Chrome")

    # New Tab
    elif "new tab" in command:
        pyautogui.hotkey("ctrl", "t")
        speak("Opening a new tab")

    # Close Tab
    elif "close tab" in command:
        pyautogui.hotkey("ctrl", "w")
        speak("Closing current tab")

    # Reopen Tab
    elif "reopen tab" in command:
        pyautogui.hotkey("ctrl", "shift", "t")
        speak("Reopening last closed tab")

    # Next Tab
    elif "next tab" in command:
        pyautogui.hotkey("ctrl", "tab")
        speak("Moving to next tab")

    # Previous Tab
    elif "previous tab" in command:
        pyautogui.hotkey("ctrl", "shift", "tab")
        speak("Moving to previous tab")

    # Time
    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak("Current time is " + current_time)

    # Chat Commands
    elif "hello" in command:
        speak("Hello! How are you?")

    elif "how are you" in command:
        speak("I am fine. How can I help you today?")

    elif "what is your name" in command:
        speak("My name is Jarvis.")

    elif "who made you" in command:
        speak("You created me using Python.")

    elif "thank you" in command:
        speak("You are welcome.")

    elif "good morning" in command:
        speak("Good morning. Have a wonderful day.")

    elif "good night" in command:
        speak("Good night. Sweet dreams.")

    elif "tell me a joke" in command:
        speak("Why do programmers prefer dark mode? Because light attracts bugs.")

    elif "what can you do" in command:
        speak("I can open Google, open YouTube, close Chrome, manage browser tabs, tell the time, restart the computer, shut down the computer, and chat with you.")
        
    elif "who is the prime minister of our India?" in command.lower():
        speak("Narendra damodar Das Modi.Who is the prime minister of our India")

    # Shutdown
    elif "shutdown" in command:
        speak("Shutting down the system")
        os.system("shutdown /s /t 5")

    # Restart
    elif "restart" in command:
        speak("Restarting the system")
        os.system("shutdown /r /t 5")

    # Cancel Shutdown
    elif "cancel shutdown" in command:
        os.system("shutdown /a")
        speak("Shutdown cancelled")

    # Stop Assistant
    elif "stop assistant" in command:
        speak("Goodbye. Have a nice day.")
        break
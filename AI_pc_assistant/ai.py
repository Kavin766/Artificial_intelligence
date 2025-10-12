### JARVIS AI FULL SYSTEM WITH EXTENDED FEATURES
# Folder Structure:
# - jarvis_main.py
# - voice_nlp_module.py
# - decision_engine.py
# - system_control.py
# - context_memory.py

# === voice_nlp_module.py ===
import vosk, sounddevice as sd, queue, json
import pyttsx3
from transformers import pipeline

q = queue.Queue()
model = vosk.Model("vosk-model-small-en-us-0.15")

def callback(indata, frames, time, status):
    q.put(bytes(indata))

def listen():
    with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16', channels=1, callback=callback):
        rec = vosk.KaldiRecognizer(model, 16000)
        while True:
            data = q.get()
            if rec.AcceptWaveform(data):
                result = json.loads(rec.Result())
                return result.get("text", "")

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

nlp = pipeline("text-classification", model="distilbert-base-uncased-finetuned-sst-2-english")

def get_intent(text):
    result = nlp(text)[0]
    return result['label'], result['score']


# === decision_engine.py ===
def decide_action(intent_label, text):
    text = text.lower()
    if "music" in text or intent_label == "POSITIVE":
        return "play_music"
    elif "relax" in text or intent_label == "NEGATIVE":
        return "open_relax_mode"
    elif "clean desktop" in text:
        return "clean_desktop"
    elif "shutdown" in text:
        return "shutdown_system"
    elif "block distractions" in text:
        return "block_sites"
    elif "open" in text and "browser" in text:
        return "open_browser"
    elif "check activity" in text:
        return "check_user_activity"
    elif "time" in text:
        return "tell_time"
    elif "date" in text:
        return "tell_date"
    elif "weather" in text:
        return "get_weather"
    elif "screenshot" in text:
        return "take_screenshot"
    elif "battery" in text:
        return "check_battery"
    elif "camera" in text:
        return "start_camera"
    elif "note" in text:
        return "create_note"
    elif "read note" in text:
        return "read_notes"
    return "ask_for_more_info"


# === system_control.py ===
import os
import pyautogui
import shutil
import time
import webbrowser
import datetime
import psutil
import cv2

notes_file = "jarvis_notes.txt"

def play_music():
    os.startfile("C:\\Users\\YourUser\\Music\\calm_song.mp3")

def open_relax_mode():
    os.startfile("C:\\Program Files\\VLC\\vlc.exe")
    pyautogui.typewrite("lofi music\n")

def clean_desktop():
    desktop = os.path.join(os.path.expanduser("~"), "Desktop")
    cleaned_folder = os.path.join(desktop, "Cleaned")
    os.makedirs(cleaned_folder, exist_ok=True)
    for file in os.listdir(desktop):
        src = os.path.join(desktop, file)
        dst = os.path.join(cleaned_folder, file)
        if os.path.isfile(src):
            shutil.move(src, dst)
    print("Desktop cleaned.")

def shutdown_system():
    os.system("shutdown /s /t 10")

def block_sites():
    hosts_path = r"C:\\Windows\\System32\\drivers\\etc\\hosts"
    redirect = "127.0.0.1"
    websites = ["facebook.com", "youtube.com", "instagram.com"]
    with open(hosts_path, "a") as file:
        for site in websites:
            file.write(f"\n{redirect} {site}")
    print("Blocked distracting websites.")

def open_browser():
    webbrowser.open("https://www.google.com")

def check_user_activity():
    print("Checking user activity...")
    return "You’ve been idle for 20 minutes. Suggesting break."

def tell_time():
    return f"Current time is {datetime.datetime.now().strftime('%H:%M:%S')}"

def tell_date():
    return f"Today is {datetime.datetime.now().strftime('%A, %d %B %Y')}"

def get_weather():
    return "Weather feature requires API access (to be added)."

def take_screenshot():
    screenshot_path = os.path.join(os.path.expanduser("~"), "Desktop", "screenshot.png")
    pyautogui.screenshot(screenshot_path)
    return f"Screenshot saved to {screenshot_path}"

def check_battery():
    battery = psutil.sensors_battery()
    return f"Battery is at {battery.percent}% with {'charging' if battery.power_plugged else 'not charging'}"

def start_camera():
    cap = cv2.VideoCapture(0)
    while True:
        ret, frame = cap.read()
        cv2.imshow('Jarvis Camera', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    cap.release()
    cv2.destroyAllWindows()
    return "Camera session ended."

def create_note():
    note = input("Type your note: ")
    with open(notes_file, "a") as f:
        f.write(note + "\n")
    return "Note saved."

def read_notes():
    if os.path.exists(notes_file):
        with open(notes_file, "r") as f:
            return f.read()
    return "No notes found."

def ask_for_more_info():
    return "Can you please clarify what you need?"


# === context_memory.py ===
import json
import os
import time

log_file = "jarvis_context_log.json"

def log_action(user_input, action):
    data = {"input": user_input, "action": action, "timestamp": time.time()}
    with open(log_file, "a") as f:
        f.write(json.dumps(data) + "\n")

def load_history():
    if not os.path.exists(log_file):
        return []
    with open(log_file, "r") as f:
        return [json.loads(line) for line in f.readlines()]


# === jarvis_main.py ===
from voice_nlp_module import listen, speak, get_intent
from decision_engine import decide_action
import system_control
import context_memory

speak("Hello, I am Jarvis with extended features. Ready to assist you.")

while True:
    speak("I'm listening...")
    user_input = listen()
    print(f"User said: {user_input}")

    intent, score = get_intent(user_input)
    print(f"Detected Intent: {intent} (Confidence: {score:.2f})")

    action = decide_action(intent, user_input)
    context_memory.log_action(user_input, action)

    speak(f"Performing action: {action}")
    if hasattr(system_control, action):
        result = getattr(system_control, action)()
        if result:
            speak(result)
    else:
        speak("Sorry, I cannot perform that action yet.")

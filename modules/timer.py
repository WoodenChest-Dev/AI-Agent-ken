import re
import time
import threading
from word2number import w2n
from engine import speak, listen_audio

def run_timer(seconds, label):
    time.sleep(seconds)
    speak(f"Times up, boss! Your timer for {label} is done!")

def parse_duration(text):
    normalized_text = text.lower()
    indo_words = {
        'satu': '1', 'dua': '2', 'tiga': '3', 'empat': '4', 'lima': '5',
        'enam': '6', 'tujuh': '7', 'delapan': '8', 'sembilan': '9', 'sepuluh': '10',
        'sebelas': '11', 'dua belas': '12', 'lima belas': '15', 'dua puluh': '20',
        'tiga puluh': '30', 'empat puluh': '40', 'lima puluh': '50'
    }
    for word, num in indo_words.items():
        normalized_text = re.sub(rf'\b{word}\b', num, normalized_text)

    words = normalized_text.split()
    converted_words = []
    for word in words:
        try:
            num = str(w2n.word_to_num(word))
            converted_words.append(num)
        except ValueError:
            converted_words.append(word)
            
    normalized_text = " ".join(converted_words)
    total_seconds = 0
    parts = []

    hours = re.findall(r'(\d+)\s*(?:jam|hour|hours)', normalized_text)
    if hours:
        h = int(hours[0])
        total_seconds += h * 3600
        parts.append(f"{h} hour" if h == 1 else f"{h} hours")

    minutes = re.findall(r'(\d+)\s*(?:menit|minute|minutes|min)', normalized_text)
    if minutes:
        m = int(minutes[0])
        total_seconds += m * 60
        parts.append(f"{m} minute" if m == 1 else f"{m} minutes")

    seconds = re.findall(r'(\d+)\s*(?:detik|second|seconds|sec)', normalized_text)
    if seconds:
        s = int(seconds[0])
        total_seconds += s
        parts.append(f"{s} second" if s == 1 else f"{s} seconds")

    if total_seconds == 0:
        numbers = re.findall(r'\d+', normalized_text)
        if numbers:
            m = int(numbers[0])
            total_seconds = m * 60
            parts.append(f"{m} minute" if m == 1 else f"{m} minutes")

    label = " and ".join(parts) if parts else "your request"
    return total_seconds, label

def handle_timer():
    speak("How long should I set the timer for, boss?")
    duration_input = listen_audio("Dengerin durasi timer...")
    
    if duration_input:
        total_sec, label_text = parse_duration(duration_input)
        if total_sec > 0:
            speak(f"Timer has been set up for {label_text}, boss!")
            timer_thread = threading.Thread(target=run_timer, args=(total_sec, label_text))
            timer_thread.daemon = True
            timer_thread.start()
        else:
            speak("I didn't get the duration clearly, boss. Timer cancelled.")
    else:
        speak("You didn't specify the duration, boss. Timer cancelled.")
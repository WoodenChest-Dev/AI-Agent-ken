import subprocess
import speech_recognition as sr
from google import genai
import config

client = genai.Client(api_key=config.GEMINI_API_KEY)

def speak(text):
    """Fungsi ngomong pake PowerShell Native (Inggris)"""
    print(f"Ken: {text}")
    try:
        clean_text = text.replace('"', '').replace("'", "")
        ps_cmd = f'Add-Type -AssemblyName System.Speech; $synth = New-Object System.Speech.Synthesis.SpeechSynthesizer; $synth.Speak("{clean_text}");'
        subprocess.run(["powershell", "-Command", ps_cmd], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception as e:
        print(f"[Error Suara]: {e}")

def listen_audio(prompt_text=None):
    """Fungsi dengerin suara via Mic"""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        if prompt_text:
            print(prompt_text)
        r.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=8)
            text = r.recognize_google(audio, language="id-ID")
            print(f"Lu: {text}")
            return text.lower()
        except Exception:
            return ""

def ask_gemini(prompt):
    """Fungsi tanya ke Gemini (Clean & Updated Format)"""
    try:
        sys_instruction = (
            "You are Ken, a cool, smart, and loyal male AI assistant like Jarvis. "
            "Understand user inputs in both Indonesian and English. "
            "ALWAYS reply in cool, natural, casual English (use words like 'boss', 'sure', 'got it'). "
            "Keep your responses short, maximum 2 sentences."
        )
        
        # Pake chat session biar ga dapet warning AFC lagi
        chat = client.chats.create(
            model='gemini-2.5-flash',
            config={'system_instruction': sys_instruction}
        )
        response = chat.send_message(prompt)
        return response.text
    except Exception as e:
        return "Sorry boss, my connection seems to be laggy."
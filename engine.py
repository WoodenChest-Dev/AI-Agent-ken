import subprocess
import speech_recognition as sr
from openai import OpenAI  # Pake OpenAI Client buat nembak OmniRoute
import config
from modules.voice_auth import verify_speaker
import json
import warnings
import time
from modules.token_tracker import reduce_token_count, set_zero_tokens

warnings.filterwarnings("ignore", category=UserWarning)

# Inisialisasi OpenAI Client mengarah ke OmniRoute lokal
client = OpenAI(
    base_url=config.OMNIROUTE_BASE_URL,
    api_key=config.OMNIROUTE_API_KEY
)

def speak(text):
    """Fungsi ngomong pake PowerShell Native (Anti-Double Voice)"""
    print(f"Jarvis: {text}")
    try:
        clean_text = text.replace('"', '').replace("'", "")
        
        subprocess.run(["taskkill", "/F", "/IM", "powershell.exe", "/FI", "WINDOWTITLE eq SpeechSynth*"], 
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        ps_cmd = f'$host.ui.RawUI.WindowTitle = "SpeechSynth"; Add-Type -AssemblyName System.Speech; $synth = New-Object System.Speech.Synthesis.SpeechSynthesizer; $synth.Speak("{clean_text}");'
        
        subprocess.run(["powershell", "-Command", ps_cmd], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception as e:
        print(f"[Error Suara]: {e}")

def listen_audio(prompt_text=None):
    """Fungsi dengerin suara via Mic"""
    r = sr.Recognizer()
    r.pause_threshold = 2.0 
    r.energy_threshold = 300 
    r.dynamic_energy_threshold = True

    with sr.Microphone() as source:
        if prompt_text:
            print(prompt_text)
            
        r.adjust_for_ambient_noise(source, duration=0.8)
        
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=15)
            
            temp_wav = "temp_input.wav"
            with open(temp_wav, "wb") as f:
                f.write(audio.get_wav_data())
            
            if not verify_speaker(temp_wav):
                print("[Voice Auth]: Suara terdeteksi bukan milik lu / noise! Mengabaikan...")
                return ""  
            
            text = r.recognize_google(audio, language="id-ID")
            print(f"Lu: {text}")
            return text.lower()
        except Exception:
            return ""

def ask_gemini(prompt):
    """Fungsi tanya Chat via OmniRoute (Auto-Fallback)"""
    sys_instruction = (
        "You are Jarvis, a cool, smart, and loyal male AI assistant like Jarvis. "
        "Understand user inputs in both Indonesian and English. "
        "ALWAYS reply in cool, natural, casual English (use words like 'sir', 'sure', 'got it'). "
        "Keep your responses short, maximum 2 sentences."
    )
    
    for attempt in range(3):
        try:
            # Pake model auto/fast atau auto/coding via OmniRoute
            response = client.chat.completions.create(
                model='auto/fast',
                messages=[
                    {"role": "system", "content": sys_instruction},
                    {"role": "user", "content": prompt}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            err_msg = str(e)
            print(f"[OmniRoute Chat Error]: {err_msg} (Attempt {attempt + 1})")
            time.sleep(2)

    return "Sorry sir, all AI backends are a bit busy right now."

def parse_intent_with_gemini(user_command):
    """Parse Intent lewat OmniRoute Gateway"""
    prompt = f"""
    Analyze this user command: "{user_command}"
    Return ONLY a raw JSON string (no markdown formatting, no ```json tags) with this structure:
    {{
      "intent": "choose ONE from [sleep, timer, games, vm, shutdown, spotify, image_search, web_search, find_phone, battery, ping_phone, restart, chat]",
      "query": "extracted target name / query (if any, else null)",
      "reply": "If intent is 'chat', write a cool, casual short reply as Gamma AI (max 2 sentences in English). Otherwise null."
    }}

    Examples:
    "setelkan lagu pemungut sampah" -> {{"intent": "spotify", "query": "pemungut sampah", "reply": null}}
    "siapa presiden indonesia" -> {{"intent": "chat", "query": null, "reply": "The President of Indonesia is Prabowo Subianto, sir."}}
    """
    
    for attempt in range(3):
        try:
            # Model 'auto' bakal nyari provider gratisan terbaik di OmniRoute
            response = client.chat.completions.create(
                model='auto',
                messages=[{"role": "user", "content": prompt}]
            )
            
            reduce_token_count()
            
            res_text = response.choices[0].message.content
            clean_json = res_text.replace("```json", "").replace("```", "").strip()
            data = json.loads(clean_json)
            data["limit_error"] = False
            return data

        except Exception as e:
            err_msg = str(e)
            print(f"[OmniRoute Intent Error]: {err_msg} (Attempt {attempt + 1})")
            time.sleep(2)

    return {
        "intent": "chat", 
        "query": user_command, 
        "reply": "All AI models are currently busy, boss. Please try again!", 
        "limit_error": False
    }
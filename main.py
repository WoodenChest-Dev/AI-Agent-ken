from engine import speak, listen_audio, ask_gemini, parse_intent_with_gemini
from modules.system_vm import handle_sleep, handle_vm, handle_shutdown, handle_restart
from modules.timer import handle_timer
from modules.games import handle_games
from modules.media import handle_spotify
from modules.browser import handle_image_search, handle_web_search
from modules.phone import handle_find_phone, handle_phone_battery, handle_send_ping
from modules.dispatcher import run
from modules.token_tracker import handle_check_token

def execute_command(command):
    # ==================== TIER 1: FAST MATCH (0 TOKEN & OFFLINE) ====================
    if any(k in command for k in ["cek token", "check token", "sisa token", "token sisa", "info token", "checking token"]):
        return run(handle_check_token), "action"
        
    elif any(k in command for k in ["go to sleep", "sleep ken", "go sleep", "good night", "exit ken"]):
        return run(handle_sleep), "exit"
    elif any(k in command for k in ["shutdown", "matiin laptop", "turn off"]):
        return run(handle_shutdown), "exit"
    elif any(k in command for k in ["restart", "reboot", "restart yourself", "restart ken", "reboot ken", "restart your system"]):
        return run(handle_restart), "exit"
    elif any(k in command for k in ["ping phone", "pink phone", "ping my phone", "send notif"]):
        return run(handle_send_ping), "action"

    # ==================== TIER 2: GEMINI INTENT PARSER ====================
    print("[Jarvis System]: Parsing intent via Omniroute...")
    parsed = parse_intent_with_gemini(command)
    
    # Kalo kena rate limit 429, paksa lempar mode exit_limit biar keluar dari loop chat
    if parsed.get("limit_error"):
        speak(parsed.get("reply"))
        return False, "limit_exit"

    intent = parsed.get("intent", "unknown")
    query = parsed.get("query") or command

    print(f"[Parsed Result]: Intent -> '{intent}' | Query -> '{query}'")

    if intent == "sleep":
        return run(handle_sleep), "exit"
    elif intent == "timer":
        return run(handle_timer), "action"
    elif intent == "games":
        return run(handle_games, query), "action"
    elif intent == "vm":
        return run(handle_vm), "action"
    elif intent == "shutdown":
        return run(handle_shutdown), "exit"
    elif intent == "restart":
        return run(handle_restart), "exit"
    elif intent == "spotify":
        return run(handle_spotify, query), "action"
    elif intent == "image_search":
        return run(handle_image_search, query), "action"
    elif intent == "web_search":
        return run(handle_web_search, query), "action"
    elif intent == "find_phone":
        return run(handle_find_phone), "action"
    elif intent == "battery":
        return run(handle_phone_battery), "action"
    elif intent == "ping_phone":
        return run(handle_send_ping), "action"

    # ==================== TIER 3: GENERAL CHAT ====================
    elif intent == "chat":
        reply_text = parsed.get("reply") or "Got it, sir!"
        speak(reply_text)
        return True, "chat"

    return False, "unknown"


def main():
    print("=== Jarvis AI IS ONLINE ===")
    speak("welcome back, sir.")
    
    wake_words = ["hey jarvis", "hei jarvis", "hai jarvis", "open jarvis", "jarivis", "wake up", "yo jarvis"]
    exit_chat_words = ["standby", "stand by", "back standby", "standby mode", "close chat mode", "close session", "exit chat mode", "keluar chat mode", "stop chat"]
    enter_chat_words = ["chat mode", "chatting mode", "mode chat", "mari ngobrol"]

    while True:
        voice_input = listen_audio()

        if any(word in voice_input for word in wake_words):
            speak("What should I do, sir?")
            
            in_chat_mode = False  # Track status apakah sedang dalam room chat aktif
            
            while True:
                command = listen_audio("Dengerin perintah/obrolan...")
                
                if command:
                    # Cek perintah keluar dari sesi/chat
                    if any(stop_word in command for stop_word in exit_chat_words):
                        speak("Standing by, sir!")
                        break

                    # Cek perintah untuk masuk ke Chat Mode secara eksplisit
                    if any(chat_word in command for chat_word in enter_chat_words):
                        in_chat_mode = True
                        speak("Entered Chat Mode, sir. I'm all ears.")
                        continue

                    success, mode = execute_command(command)
                    
                    if mode == "chat":
                        in_chat_mode = True  # Otomatis aktifkan mode chat jika Gemini membalas obrolan
                        continue
                    elif mode == "action":
                        # Jika perintah eksekusi biasa (spotify, search, dll) selesai, keluar ke standby
                        if not in_chat_mode:
                            break
                        continue
                    elif mode in ["exit", "limit_exit"]:
                        # Kalo perintah kelar ATAU kena limit API 429, LANGSUNG BREAK KELUAR KE STANDBY
                        break
                    else:
                        speak("Sorry sorry sir, I didn't get that command.")
                        if not in_chat_mode:
                            break
                else:
                    # Kalo hening (gak ada suara / suara diabaikan Voice Auth)
                    if in_chat_mode:
                        # Tetap bertahan di room chat walau hening
                        continue
                    else:
                        # Kalo di mode biasa dan hening, KASIH UCAPAN KELUAR sebelum sleep/standby!
                        speak("No command detected. Going to standby mode, sir.")
                        break

if __name__ == "__main__":
    main()
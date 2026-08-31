from engine import speak, listen_audio, ask_gemini
from modules.system_vm import handle_sleep, handle_vm, handle_shutdown, handle_restart
from modules.timer import handle_timer
from modules.games import handle_games
from modules.media import handle_spotify
from modules.browser import handle_image_search, handle_web_search
from modules.phone import handle_find_phone, handle_phone_battery, handle_send_ping
from modules.dispatcher import run

def execute_command(command):
    """Router Perintah - Bersih & Sangat Terstruktur via Dispatcher"""

    # 1. Sleep Agent
    if any(k in command for k in ["go to sleep", "sleep ken", "go sleep", "good night", "turn off ken", "exit ken"]):
        return run(handle_sleep)

    # 2. Timer
    elif "timer" in command or "ingetin" in command or "remind" in command:
        return run(handle_timer)

    # 3. Games
    elif any(k in command for k in ["terraria", "taskbar hero", "taskbarhero", "roblox"]):
        return run(handle_games, command)

    # 4. Kali Linux VM
    elif any(k in command for k in ["kali linux", "open kali", "buka kali", "start kali"]):
        return run(handle_vm)

    # 5. Shutdown Windows
    elif any(k in command for k in ["shutdown", "matiin laptop", "turn off"]):
        return run(handle_shutdown)

    # 6. Spotify
    elif any(k in command for k in ["spotify", "lagu", "music", "song"]):
        return run(handle_spotify, command)

    # 7. Image Search
    elif any(k in command for k in ["gambar", "image", "photo", "foto"]):
        return run(handle_image_search, command)

    # 8. Web Browsing / Search
    elif any(k in command for k in ["search", "cari", "googling", "open browser", "buka browser", "browse"]):
        return run(handle_web_search, command)

    # 9. Features HP 
    elif any(k in command for k in ["find my phone", "where is my phone", "cari hp", "bunyiin hp", "ring phone"]):
        return run(handle_find_phone)

    elif any(k in command for k in ["phone battery", "baterai hp", "batere hp", "cek hp", "my phone battery"]):
        return run(handle_phone_battery)

    elif any(k in command for k in ["ping phone", "kirim notif hp", "send note to phone", "ping my phone", "pink my phone", "send notif"]):
        return run(handle_send_ping)

    # 10. Restart (GANTI JADI 'elif', JANGAN 'if')
    elif any(k in command for k in ["restart ken", "ken restart", "reboot ken", "restart yourself", "restart sistem"]):
        return run(handle_restart)

    # Fallback jika perintah tidak ada yang cocok
    else:
        return False

    

def main():
    print("=== KEN AI IS ONLINE (SMART RETRY MODE) ===")
    speak("I'm ready, boss.")
    
    wake_words = ["hey ken", "hei ken", "hai ken", "hai can", "hey can", "hei can", "open ken", "ken", "can", "wake up", "listen me", "wake up can", "wake up ken", "listen me ken", "listen me can"]

    while True:
        voice_input = listen_audio()

        if any(word in voice_input for word in wake_words):
            speak("What should I do, boss?")
            
            # Loop khusus dengerin perintah sampai berhasil atau user diem
            while True:
                command = listen_audio("Dengerin perintah...")
                
                if command:
                    success = execute_command(command)
                    if success:
                        # Kalo perintah berhasil dieksekusi, keluar dari loop dengerin perintah & balik standby
                        break
                    else:
                        # Kalo perintah ga cocok (salah denger/typo), Ken minta ulangi & TETEP DENGERIN
                        speak("Sorry boss, I didn't get that command. Can you repeat?")
                else:
                    # Kalo user diem / ga ada suara yang masuk, baru Ken masuk mode sleep/standby
                    speak("I'll go to sleep, boss.")
                    break

if __name__ == "__main__":
    main()
import os
import config
from engine import speak

def handle_games(command):
    if "terraria" in command:
        speak("Launching Terraria on Steam for you, boss!")
        os.startfile(f"steam://rungameid/{config.TERRARIA_STEAM_ID}")
        return True

    elif "taskbar hero" in command or "taskbarhero" in command:
        speak("Launching Taskbar Hero on Steam, boss!")
        os.startfile(f"steam://rungameid/{config.TASKBAR_HERO_STEAM_ID}")
        return True

    elif "roblox" in command:
        speak("Opening Roblox application, boss!")
        
        try:
            os.startfile("roblox://")
            
        except Exception:
            speak("Failed to launch Roblox. Make sure Roblox Player is installed on your PC.")
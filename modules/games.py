import os
import config
from engine import speak

def handle_games(game_name=""):
    game = str(game_name).lower() if game_name else ""

    if "terraria" in game:
        speak("Launching Terraria on Steam for you, boss!")
        os.startfile(f"steam://rungameid/{config.TERRARIA_STEAM_ID}")
        return True

    elif "taskbar" in game or "hero" in game:
        speak("Launching Taskbar Hero on Steam, boss!")
        os.startfile(f"steam://rungameid/{config.TASKBAR_HERO_STEAM_ID}")
        return True

    elif "roblox" in game:
        speak("Opening Roblox application, boss!")
        try:
            os.startfile("roblox://")
            return True
        except Exception:
            speak("Failed to launch Roblox. Make sure Roblox Player is installed on your PC.")
            return False
            
    else:
        speak("Sorry boss, I don't have that game registered in my system.")
        return False
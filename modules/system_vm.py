import os
import sys
import subprocess
import config
from engine import speak, listen_audio

def handle_sleep():
    speak("Going to sleep now, boss. Call me whenever you need me!")
    sys.exit()

def handle_restart():
    """Fungsi buat auto-restart Ken tanpa perlu di-run manual dari CMD"""
    speak("Restarting my system now, boss. Give me a second!")
    # Memanggil ulang executable Python beserta script ken.py ini
    os.execv(sys.executable, ['python'] + sys.argv)

def handle_vm():
    speak("What's the password?")
    pass_input = listen_audio("Dengerin jawaban password...")
    
    if any(p in pass_input for p in ["owner", "i'm your owner", "iam your owner", "im your owner"]):
        speak("Roger that, boss! Starting Kali Linux right now.")
        try:
            subprocess.Popen([config.VBOX_PATH, "startvm", config.VM_NAME, "--type", "gui"])
        except Exception:
            speak("Failed to open VirtualBox, boss. Please check the installation.")
    else:
        speak("Access denied! Your password was wrong.")

def handle_shutdown():
    speak("Are you sure you want to shut down, boss?")
    confirm = listen_audio("Konfirmasi shutdown...")
    if any(c in confirm for c in ["ya", "iyo", "yes", "sure", "yep"]):
        speak("I'm on it, boss. The laptop will shut down in 10 seconds. See ya!")
        os.system("shutdown /s /t 10")
    else:
        speak("Cancelled. I'll stay on standby mode, boss.")
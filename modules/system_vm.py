import os
import sys
import time
import subprocess
import config
import psutil
from engine import speak, listen_audio

def handle_sleep():
    speak("Going to sleep now, boss. Call me whenever you need me!")
    time.sleep(1)
    # Keluar secara bersih tanpa kill paksa
    sys.exit(0)

def handle_restart():
    speak("Restarting my system now, boss. Give me a second!")
    time.sleep(1.2)
    
    # Ambil nama file utama yang lagi jalan (misal: main.py)
    script_path = sys.argv[0]
    
    # Launch proses baru terpisah yang terhubung ke terminal yang sama lewat CMD shell
    subprocess.Popen(f'"{sys.executable}" "{script_path}"', shell=True)
    
    # Paksa bunuh proses Python saat ini beserta seluruh thread I/O-nya
    os._exit(0)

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

def close_all_user_apps():
    """Nutup semua aplikasi UI pengguna, kecualikan skrip sendiri & proses sistem dasar"""
    current_pid = os.getpid()
    
    system_processes = [
        "explorer.exe", "svchost.exe", "lsass.exe", "csrss.exe", 
        "services.exe", "winlogon.exe", "taskmgr.exe", "smss.exe",
        "dwm.exe", "ctfmon.exe", "cmd.exe", "conhost.exe", "powershell.exe",
        "windowsterminal.exe"
    ]
    
    for proc in psutil.process_iter(['pid', 'name']):
        try:
            # Lewatin PID skrip KenAI ini sendiri
            if proc.info['pid'] == current_pid:
                continue
                
            pname = proc.info['name'].lower()
            
            # Lewatin proses sistem dasar
            if pname in system_processes:
                continue
            
            # Terakhir, terminate aplikasi UI sisanya
            proc.terminate()
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass

    time.sleep(2)

def handle_shutdown():
    speak("Are you sure you want to shut down, boss?")
    confirm = listen_audio("Konfirmasi shutdown...")
    if any(c in confirm for c in ["ya", "iyo", "yes", "sure", "yep"]):
        speak("I'm on it, boss. Closing all applications now. See ya!")
        
        # 1. Close semua aplikasi user lain
        close_all_user_apps()
        
        # 2. Jalanin perintah shutdown Windows (tunda 5-10 detik)
        os.system("shutdown /s /t 5")
        
        # 3. Keluar dari skrip KenAI & tutup CMD-nya sendiri
        sys.exit(0)
    else:
        speak("Cancelled. I'll stay on standby mode, boss.")
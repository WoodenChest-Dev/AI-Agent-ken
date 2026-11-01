import subprocess
import json
import config
from engine import speak

def get_device_identifier():
    """Mengembalikan tuple (identifier, is_name_flag)"""
    try:
        # Cek via json-output
        result = subprocess.run([config.KDE_CLI, "-a", "--json-output"], capture_output=True, text=True)
        if result.stdout:
            devices = json.loads(result.stdout)
            if isinstance(devices, dict):
                for dev_id, info in devices.items():
                    # Ambil name kalau ada, atau dev_id
                    name = info.get("name")
                    if name:
                        return name, True
                    return dev_id, False
            elif isinstance(devices, list) and len(devices) > 0:
                dev = devices[0]
                name = dev.get("name")
                if name:
                    return name, True
                return dev.get("id"), False
    except Exception as e:
        print(f"[Phone Module Error]: {e}")

    # Fallback method parsing output text biasa (-l)
    try:
        res = subprocess.run([config.KDE_CLI, "-l"], capture_output=True, text=True)
        lines = res.stdout.strip().split("\n")
        for line in lines:
            if "reachable" in line.lower() or "paired" in line.lower():
                # Contoh baris: "- Y02t: eda123... (reachable)"
                parts = line.split(":")
                if len(parts) >= 2:
                    dev_name = parts[0].replace("-", "").strip()
                    return dev_name, True
    except Exception:
        pass

    return None, False

def handle_find_phone():
    """Ngebunyiin HP kalau lu lupa naro di mana"""
    identifier, is_name = get_device_identifier()
    if identifier:
        speak("Ringing your phone now, boss!")
        flag = "-n" if is_name else "-d"
        subprocess.run([config.KDE_CLI, flag, identifier, "--ring"], 
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return True
    else:
        speak("Sorry boss, I cannot reach your phone. Make sure KDE Connect is running.")
        return True

def handle_phone_battery():
    """Ngecek status persenan baterai HP"""
    identifier, is_name = get_device_identifier()
    if identifier:
        try:
            flag = "-n" if is_name else "-d"
            res = subprocess.run([config.KDE_CLI, flag, identifier, "--battery"], capture_output=True, text=True)
            output = res.stdout.strip()
            if output:
                speak(f"Your phone battery status: {output}, boss!")
                return True
            else:
                speak("Checking battery status, but got no response from your phone, boss.")
                return True
        except Exception:
            speak("Failed to fetch phone battery status, boss.")
    else:
        speak("Phone is not connected to Ken, boss.")

def handle_send_ping(message="Ping from Ken AI"):
    """Ngirim notifikasi teks cepat dari laptop ke HP"""
    identifier, is_name = get_device_identifier()
    if identifier:
        speak("Sending notification to your phone, boss!")
        flag = "-n" if is_name else "-d"
        subprocess.run([config.KDE_CLI, flag, identifier, "--ping-msg", message], 
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return True
    else:
        speak("Phone is offline, boss.")
        return True
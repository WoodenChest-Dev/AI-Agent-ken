import os
import json
from datetime import datetime, timedelta

TRACKER_FILE = "token_tracker.json"
MAX_DAILY_REQUESTS = 20

def get_last_reset_time():
    now = datetime.now()
    reset_today = now.replace(hour=7, minute=0, second=0, microsecond=0)
    if now < reset_today:
        return reset_today - timedelta(days=1)
    return reset_today

def get_next_reset_time():
    return (get_last_reset_time() + timedelta(days=1)).strftime("%d-%m-%Y %H:%M WIB")

def init_tracker():
    last_reset_str = get_last_reset_time().strftime("%Y-%m-%d %H:%M")
    
    if os.path.exists(TRACKER_FILE):
        try:
            with open(TRACKER_FILE, "r") as f:
                data = json.load(f)
            # Kalau file lokal dibuat di siklus hari/jam yang sama, pakai data itu
            if data.get("last_reset_cycle") == last_reset_str:
                return data
        except Exception:
            pass

    # Kalo belum ada / udah beda siklus reset (lewat jam 07:00 WIB), buat baru
    new_data = {
        "last_reset_cycle": last_reset_str,
        "remaining_requests": MAX_DAILY_REQUESTS,
        "reset_time": get_next_reset_time()
    }
    save_tracker(new_data)
    return new_data

def save_tracker(data):
    with open(TRACKER_FILE, "w") as f:
        json.dump(data, f, indent=4)

def reduce_token_count():
    data = init_tracker()
    if data["remaining_requests"] > 0:
        data["remaining_requests"] -= 1
        save_tracker(data)

def set_zero_tokens():
    """PAKSA TIMPA FILE JSON JADI 0 TANPA BACA CACHE LAMA"""
    last_reset_str = get_last_reset_time().strftime("%Y-%m-%d %H:%M")
    forced_data = {
        "last_reset_cycle": last_reset_str,
        "remaining_requests": 0,
        "reset_time": get_next_reset_time()
    }
    # Tulis langsung ke file fisik!
    with open(TRACKER_FILE, "w") as f:
        json.dump(forced_data, f, indent=4)

def handle_check_token():
    from engine import speak
    data = init_tracker()
    
    sisa = data["remaining_requests"]
    reset_at = data["reset_time"]
    
    print("\n======================================")
    print(f"Sisa Token           : {sisa}")
    print(f"Reset Token          : {reset_at}")
    print(f"Sisa Perkiraan Ngobrol: {sisa}")
    print(f"Sisa Pertanyaan      : {sisa}")
    print(f"Sisa Jawaban         : {sisa}")
    print("======================================\n")
    
    speak(f"You have {sisa} requests remaining, boss. Reset time is at {reset_at}.")
    return True
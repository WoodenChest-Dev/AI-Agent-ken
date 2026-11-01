import os
from dotenv import load_dotenv

# ==================== CONFIGURATION ====================
load_dotenv()

# Ambil konfigurasi OmniRoute
OMNIROUTE_API_KEY = os.getenv("OMNIROUTE_API_KEY", "sk-8970d99d49f9f022-efea1f-7706b354")
OMNIROUTE_BASE_URL = os.getenv("OMNIROUTE_BASE_URL", "http://localhost:20128/v1")

# VirtualBox Settings
VBOX_PATH = r"C:\Program Files\Oracle\VirtualBox\VBoxManage.exe"
VM_NAME = "KaliLinux"

# Spotify
MY_PLAYLIST_URL = "https://open.spotify.com/playlist/PASTE_LINK_PLAYLIST_LU_DI_SINI"

# Steam AppIDs
TERRARIA_STEAM_ID = "105600"
TASKBAR_HERO_STEAM_ID = "2381280"

# KDE Connect CLI Path
KDE_CLI = r"C:\Program Files\KDE Connect\bin\kdeconnect-cli.exe"
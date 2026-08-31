import os
from dotenv import load_dotenv

# ==================== CONFIGURATION ====================
# Ini bakal ngebaca isi file .env
load_dotenv()

# Ambil variabel GEMINI_API_KEY dari .env
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# VirtualBox Settings
VBOX_PATH = r"C:\Program Files\Oracle\VirtualBox\VBoxManage.exe"
VM_NAME = "KaliLinux"

# Spotify
MY_PLAYLIST_URL = "https://open.spotify.com/playlist/PASTE_LINK_PLAYLIST_LU_DI_SINI"

# Steam AppIDs
TERRARIA_STEAM_ID = "105600"
TASKBAR_HERO_STEAM_ID = "2381280"

# KDE Connect CLI Path (Standard Default Path Windows)
KDE_CLI = r"C:\Program Files\KDE Connect\bin\kdeconnect-cli.exe"
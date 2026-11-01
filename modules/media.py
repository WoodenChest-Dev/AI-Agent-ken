import webbrowser
import config
from engine import speak

def handle_spotify(query=None):
    # Kalau query mengandung kata playlist
    if query and any(k in query.lower() for k in ["playlist", "favorit", "my music"]):
        speak("Opening your favorite playlist on Spotify, boss!")
        webbrowser.open(config.MY_PLAYLIST_URL)
        return True
    
    # Kalau ada nama lagu / penyanyi spesifik hasil ekstraksi Gemini
    elif query and query.strip():
        clean_query = query.strip()
        speak(f"Searching for {clean_query} on Spotify, boss!")
        webbrowser.open(f"https://open.spotify.com/search/{clean_query}")
        return True
    
    # Kalau cuma bilang "buka spotify" tanpa judul lagu
    else:
        speak("Opening Spotify for you, boss.")
        webbrowser.open("https://open.spotify.com")
        return True
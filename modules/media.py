import webbrowser
import config
from engine import speak

def handle_spotify(command):
    if any(k in command for k in ["my playlist", "playlist gue", "playlist gua", "playlist saya", "my music"]):
        speak("Opening your favorite playlist on Spotify, boss!")
        webbrowser.open(config.MY_PLAYLIST_URL)
        return True
    else:
        song_query = command
        for key in ["play song", "play music", "play lagu", "putar lagu", "cari lagu", "search song", "open spotify and play", "spotify", "lagu", "music", "song"]:
            song_query = song_query.replace(key, "")
        song_query = song_query.strip()

        if song_query:
            speak(f"Searching for {song_query} on Spotify, boss!")
            webbrowser.open(f"https://open.spotify.com/search/{song_query}")
        else:
            speak("Opening Spotify for you, boss.")
            webbrowser.open("https://open.spotify.com")
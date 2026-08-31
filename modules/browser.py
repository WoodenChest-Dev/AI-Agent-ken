import webbrowser
from engine import speak

def handle_image_search(command):
    query = command
    for key in ["cari gambar", "search image", "search photo", "gambar", "image", "photo", "foto"]:
        query = query.replace(key, "")
    query = query.strip()
    
    if query:
        speak(f"Here are the images for {query}, boss!")
        webbrowser.open(f"https://www.google.com/search?tbm=isch&q={query}")
        return True
    else:
        speak("What image are you looking for, boss?")

def handle_web_search(command):
    query = command
    for key in ["open browser and search", "open browser", "buka browser", "searching", "search for", "search", "googling tentang", "googling", "cari tentang", "cari"]:
        query = query.replace(key, "")
    query = query.strip()
    
    if query:
        speak(f"Here are the search results, boss!")
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return True
    else:
        speak("Opening browser for you, boss.")
        webbrowser.open("https://www.google.com")
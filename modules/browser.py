import webbrowser
from engine import speak

def handle_image_search(query):
    # query di sini udah bersih dari kata "cari", "gambar", dll. Hasil bawaan Gemini!
    if query:
        speak(f"Here are the images for {query}, boss!")
        webbrowser.open(f"https://www.google.com/search?tbm=isch&q={query}")
        return True
    else:
        speak("What image are you looking for, boss?")
        return False

def handle_web_search(query):
    if query:
        speak(f"Here are the search results, boss!")
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return True
    else:
        speak("Opening browser for you, boss.")
        webbrowser.open("https://www.google.com")
        return True
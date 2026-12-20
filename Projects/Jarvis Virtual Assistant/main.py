import speech_recognition as sr
import webbrowser
import pyttsx3
import music_library
import requests

# recognizer = sr.Recognizer()
newsapi = "10378a44ddd74222af31c1ef8b033aa8"

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def commandProcess(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open instagram" in c.lower():
        webbrowser.open("https://instagram.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open chatgpt" in c.lower():
        webbrowser.open("https://chatgpt.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = music_library.music[song]
        webbrowser.open(link)
    elif "news" in c.lower():
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}")
        if r.status_code == 200:
            #Parse the data response
            data = r.json()

            # extract the articles
            articles = data.get('articles',[])

            # Print the headlines
            for article in articles:
                speak(article['title']) 
    else:
        # let openAI handle the request
        pass

if __name__ == "__main__":
    speak("Initializing Jarvis.....")
    while True:
        # Listen for wake word "Jarvis"
        r = sr.Recognizer()
        
        print("Recognizing.......")
        try:
            with sr.Microphone() as source:
                print("Listening.......")
                r.adjust_for_ambient_noise(source)
                audio = r.listen(source, timeout=1, phrase_time_limit=4)
            word = r.recognize_google(audio)
            words = word.lower()
            if words == "jarvis":
                speak("Ya")
                # Listen for Command
                with sr.Microphone() as source:
                    print("Jarvis Active.......")
                    audio = r.listen(source)
                command = r.recognize_google(audio)

                commandProcess(command)

        except Exception as e:
            print(f"Error: {e}")
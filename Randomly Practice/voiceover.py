import pyttsx3
import speech_recognition as sr
import webbrowser
import pyaudio
# Initialize text-to-speech
engine = pyttsx3.init()
engine.setProperty('rate', 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening....")
        r.pause_threshold = 1
        audio = r.listen(source)
        try:
            print("Recognizing...")
            query = r.recognize_google(audio, language='en-in')
            print(f"You said: {query}")
            return query.lower()
        except:
            return ""

def open_website(query):
    sites = {
        "whatsapp":"https://www.whatsapp.com",
        "youtube":"https://www.youtube.com",
        "instagram":"https://www.instagram.com",
        "facebook":"https://www.facebook.com",
        "twitter":"https://www.twitter.com",
        "google":"https://www.google.com",
        "chatgpt":"https://chat.openai.com",
        "github":"https://www.github.com",
        "w3schools":"https://www.w3schools.com",
        "getbootstrap":"https://www.getbootstrap.com",
        "codewithharry":"https://www.codewithharry.com" 
    }

    for site in sites:
        if site in query:
            speak(f"Opening {site}")
            webbrowser.open(sites[site])
            return

    # If no site matches
    speak("Sorry, I don't know that website.")

# Main program
if __name__ == "__main__":
    speak("Hey! I'm your voice assistant. What should I open?")

    while True:
        query = listen()

        if query == "":
            continue
        elif "open" in query:
            open_website(query)
        elif "exit" in query or "quit" in query or "stop" in query:
            speak("Goodbye!")
            break
        else:
            speak("Please say something like 'open YouTube' or 'open Google'")

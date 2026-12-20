import pyttsx3, random

engine = pyttsx3.init()

moods = [
    "I feel Powerful Today.",
    "The System is evolving.",
    "Creativity Level Rising",
    "Human Detected, Interesting.",
    "Code is my Heartbeat."
]

mood = random.choice(moods)
print("AI says: ", mood)

engine.say(mood)
engine.runAndWait()
# Repeat program 4 for a list of such words to be censored.

words = ["Donkey","Monkey","Lion","Tiger","Eagle"]

with open("animals.txt") as f:
    content = f.read()

for word in words:
    content = content.replace(word,"#"*len(words))

with open("animals.txt", "w") as f:
    f.write(content)

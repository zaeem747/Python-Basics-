# Write a program to read the text from a given file ‘poems.txt’ and find out
# whether it contains the word ‘twinkle’.

with open("poem.txt",errors="ignore") as f:
    content = f.read()
    if "twinkle" in content:
        print("The word Twinkle presents in Content")
    else:
        print("The word Twinkle is not presents in Content")

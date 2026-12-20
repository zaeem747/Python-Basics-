import os

cmd = input("Say Command (Open Chrome / Open Notepad): ").lower()

if "chrome" in cmd:
    os.system("Start Chrome")
elif "notepad" in cmd:
    os.system("Start Notepad")
elif "vlc" in cmd:
    os.system("Start VLC")
else:
    print("Command Not Recognized ")
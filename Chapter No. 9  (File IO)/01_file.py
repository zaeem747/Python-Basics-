f = open("file.txt", "r",  errors="ignore")
data = f.read()
print(data)
f.close()
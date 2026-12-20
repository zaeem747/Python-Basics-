import qrcode

img = qrcode.make("https://www.youtube.com/watch?v=yd6uxnBIIQg")
img.save("yt.png")

print("Done! Saved")
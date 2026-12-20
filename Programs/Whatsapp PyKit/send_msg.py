# import pywhatkit

# # Send message to a WhatsApp group
# pywhatkit.sendwhatmsg_to_group(
#     group_id="BIldJR9n24GBTD3fuQbomS",
#     message="Hello Group Walon!",
#     time_hour=1,
#     time_min=41
# )

import pyautogui
import time

message = "Hello Group Walon!"

# 5 seconds to switch to WhatsApp
time.sleep(10)

for i in range(10):
    pyautogui.write(message)
    pyautogui.press("enter")
    
    print(f"Sent {i+1}")
    
    time.sleep(1)
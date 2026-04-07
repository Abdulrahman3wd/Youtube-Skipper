import pyautogui
import time
import threading
import os
from pystray import Icon, Menu, MenuItem
from PIL import Image

pyautogui.FAILSAFE = True

base_path = os.path.dirname(os.path.abspath(__file__))
image_path = os.path.join(base_path, "skip_button.png")

running = True

def skip_loop():
    global running
    while running:
        try:
            location = pyautogui.locateOnScreen(
                image_path,
                confidence=0.6
            )

            if location:
                x, y = pyautogui.center(location)
                pyautogui.click(x, y)
                print(f"Clicked Skip at ({x}, {y})")
                time.sleep(2)
            else:
                time.sleep(0.5)

        except Exception as e:
            time.sleep(1)


def on_exit(icon, item):
    global running
    running = False
    icon.stop()



threading.Thread(target=skip_loop, daemon=True).start()


icon_image = Image.open(os.path.join(base_path, "icon.png"))
menu = Menu(MenuItem("Exit", on_exit))

icon = Icon("YouTube Skipper", icon_image, "YouTube Skipper", menu)

print("Running in system tray...")
icon.run()
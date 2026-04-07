import pyautogui
import time
import threading
import os
import sys
from pystray import Icon, Menu, MenuItem
from PIL import Image

pyautogui.FAILSAFE = True


def resource_path(relative_path):
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), relative_path)

image_path = resource_path("skip_button.png")
icon_path = resource_path("icon.png")

running = True

def skip_loop():
    global running
    print("Skip loop started")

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
            print(f"Error in loop: {e}")
            time.sleep(1)


def on_exit(icon, item):
    global running
    running = False
    icon.stop()
    print("Program exited")


threading.Thread(target=skip_loop, daemon=True).start()

icon_image = Image.open(icon_path)

menu = Menu(MenuItem("Exit", on_exit))

icon = Icon("YouTube Skipper", icon_image, "YouTube Skipper", menu)

print("Running in system tray...")

icon.run()
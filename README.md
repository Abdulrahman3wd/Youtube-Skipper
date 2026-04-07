# 🎬 YouTube Ad Skipper (Python)

A simple Python tool that automatically detects and clicks the **Skip Ads** button on YouTube videos.

---

## ⚙️ Features

- Runs in the background (System Tray)
- Automatically clicks the Skip button when it appears
- Can be packaged as an EXE file
- Includes an Exit option to stop the program
- No manual interaction required

---

## 🧠 How It Works

The program uses:

- `pyautogui` → for screen detection and clicking
- `pystray` → to show a system tray icon
- `Pillow (PIL)` → to load and display the tray icon

---

## 📦 Requirements (for Python version)

```bash
pip install pyautogui pystray pillow opencv-python

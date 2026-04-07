# 🎬 YouTube Ad Skipper (Python)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Status](https://img.shields.io/badge/status-active-brightgreen)
![Platform](https://img.shields.io/badge/platform-Windows-lightgrey)

A lightweight Python tool that automatically detects and clicks the **Skip Ads** button on YouTube videos.

---

## 📸 Preview

> Add your screenshots or GIF here

![Demo](assets/demo.gif)

---

## ⚙️ Features

- Runs silently in the background (System Tray)
- Automatically detects and clicks the Skip button
- Lightweight and fast
- Can be compiled into a standalone `.exe`
- Easy to start and stop via tray menu

---

## 🧠 How It Works

- Captures the screen using `pyautogui`
- Searches for the Skip button image using template matching
- Clicks automatically when detected
- Runs continuously in a background thread

---

## 📦 Requirements

Install dependencies:

```bash
pip install pyautogui pystray pillow opencv-python

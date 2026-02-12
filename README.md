# 🎵 Gesture-Controlled Spotify Controller

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Hand%20Tracking-orange)
![Status](https://img.shields.io/badge/Project-Active-success)

Control Spotify using hand gestures in real-time.  
No keyboard. No mouse. Just gestures. ✋✨

</div>

---

## 🚀 Overview

This project uses **Computer Vision** to detect hand gestures via webcam and control Spotify playback.

It leverages:

- 🖥 OpenCV for video capture  
- ✋ MediaPipe for hand tracking  
- 🎛 PyAutoGUI for system media control  

---

## 🎮 Gesture Controls

| Gesture        | Action            |
|---------------|------------------|
| ✋ Open Palm   | Play / Pause     |
| 👆 1 Finger    | Next Track       |
| ✌ 2 Fingers    | Previous Track   |
| ✊ Fist         | Volume Down      |

---

## 🧠 How It Works

1. Webcam captures real-time video
2. MediaPipe detects 21 hand landmarks
3. Finger-count logic interprets gestures
4. PyAutoGUI simulates media key presses
5. Spotify responds instantly

No Spotify API required.

---

## 🛠 Tech Stack

- Python 3.10–3.12 (Recommended: 3.12)
- OpenCV
- MediaPipe
- PyAutoGUI

---

## 📦 Installation

### 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/spotify-gesture-control.git
cd spotify-gesture-control

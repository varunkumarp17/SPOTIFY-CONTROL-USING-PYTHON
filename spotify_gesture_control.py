import cv2
import mediapipe as mp
import pyautogui
import time
import os

pyautogui.FAILSAFE = False

# -----------------------------
# Open Spotify
# -----------------------------
try:
    os.startfile("spotify:")
    print("Opening Spotify...")
    time.sleep(4)
except:
    print("Spotify open failed")

# -----------------------------
# MediaPipe Setup
# -----------------------------
BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode

options = HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path="hand_landmarker.task"),
    running_mode=VisionRunningMode.VIDEO,
    num_hands=1
)

landmarker = HandLandmarker.create_from_options(options)

# -----------------------------
# Camera
# -----------------------------
cap = cv2.VideoCapture(0)
last_action_time = 0
cooldown = 0.4   # 🔥 FAST response
action_text = ""

print("Gesture Control Started")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    timestamp = int(time.time() * 1000)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
    result = landmarker.detect_for_video(mp_image, timestamp)

    if result.hand_landmarks:
        landmarks = result.hand_landmarks[0]

        fingers = 0
        tips = [8, 12, 16, 20]

        for tip in tips:
            if landmarks[tip].y < landmarks[tip - 2].y:
                fingers += 1

        thumb_up = landmarks[4].y < landmarks[3].y
        current_time = time.time()

        if current_time - last_action_time > cooldown:

            # 👍 Volume Up
            if thumb_up and fingers == 0:
                pyautogui.press("volumeup", presses=2)
                action_text = "Volume Up"

            # ✊ Volume Down
            elif fingers == 0:
                pyautogui.press("volumedown", presses=2)
                action_text = "Volume Down"

            # 👆 Next Track
            elif fingers == 1:
                pyautogui.hotkey("ctrl", "right")
                action_text = "Next Track"

            # ✌ Previous Track
            elif fingers == 2:
                pyautogui.hotkey("ctrl", "left")
                action_text = "Previous Track"

            # ✋ Play / Pause
            elif fingers >= 4:
                pyautogui.press("space")
                action_text = "Play / Pause"

            last_action_time = current_time

    cv2.putText(frame, action_text, (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1,
                (0, 255, 0), 2)

    cv2.imshow("Spotify Gesture Control", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

import cv2
import mediapipe as mp
import keyboard
import pygetwindow as gw
import time
import os

# -----------------------------
# Open & Focus Spotify
# -----------------------------
try:
    os.startfile("spotify:")
    print("Opening Spotify...")
    time.sleep(6)

    windows = gw.getWindowsWithTitle("Spotify")
    if windows:
        windows[0].activate()
        time.sleep(1)
        keyboard.send("play/pause media")
        print("Spotify Focused & Playing")

except Exception as e:
    print("Spotify error:", e)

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
# Camera Setup
# -----------------------------
cap = cv2.VideoCapture(0)

last_volume_time = 0
last_action_time = 0

VOLUME_DELAY = 0.1
ACTION_DELAY = 0.8

action_text = ""

print("Gesture Control Started...")
print("Press Q to Quit")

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

        # FAST VOLUME
        if current_time - last_volume_time > VOLUME_DELAY:

            if thumb_up and fingers == 0:
                keyboard.send("volume up")
                action_text = "Volume Up"
                last_volume_time = current_time

            elif fingers == 0:
                keyboard.send("volume down")
                action_text = "Volume Down"
                last_volume_time = current_time

        # MEDIA CONTROLS
        if current_time - last_action_time > ACTION_DELAY:

            if fingers == 1:
                keyboard.send("next track")
                action_text = "Next Track"
                last_action_time = current_time

            elif fingers == 2:
                keyboard.send("previous track")
                action_text = "Previous Track"
                last_action_time = current_time

            elif fingers >= 4:
                keyboard.send("play/pause media")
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
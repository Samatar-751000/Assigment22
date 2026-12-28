from ctypes import POINTER, cast
import math
import os
import time
import urllib.request
from comtypes import CLSCTX_ALL
import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import numpy as np
import pyautogui
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

# --- 1. Automatically Download MediaPipe Model File ---
model_path = "hand_landmarker.task"
if not os.path.exists(model_path):
  print("Downloading MediaPipe hand landmarker model...")
  url = "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task"
  urllib.request.urlretrieve(url, model_path)
  print("Download complete!")

# --- 2. Initialize Audio Control (Windows pycaw setup) ---
audio_available = False
try:
  devices = AudioUtilities.GetSpeakers()
  interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
  volume = cast(interface, POINTER(IAudioEndpointVolume))
  vol_range = volume.GetVolumeRange()
  min_vol, max_vol = vol_range[0], vol_range[1]
  audio_available = True
except Exception as e:
  print(f"Audio control notice: {e}. Visual bar will still work.")

# --- 3. Initialize Modern MediaPipe Hand Landmarker ---
base_options = python.BaseOptions(model_asset_path=model_path)
options = vision.HandLandmarkerOptions(
    base_options=base_options,
    running_mode=vision.RunningMode.VIDEO,
    num_hands=1,
)
detector = vision.HandLandmarker.create_from_options(options)

# MediaPipe Standard Hand Connections for drawing full skeleton
HAND_CONNECTIONS = [
    (0, 1),
    (1, 2),
    (2, 3),
    (3, 4),  # Thumb
    (0, 5),
    (5, 6),
    (6, 7),
    (7, 8),  # Index
    (5, 9),
    (9, 10),
    (10, 11),
    (11, 12),  # Middle
    (9, 13),
    (13, 14),
    (14, 15),
    (15, 16),  # Ring
    (13, 17),
    (17, 18),
    (18, 19),
    (19, 20),  # Pinky
    (0, 17),  # Palm base
]

# --- 4. Initialize Webcam ---
cap = cv2.VideoCapture(0)
mode = "v"  # 'v' for Volume, 'z' for Zoom
locked = False
print(
    f"Current Mode: {'VOLUME' if mode == 'v' else 'ZOOM'}. Press 'm' to switch,"
    " 'SPACE' to lock, 'q' to quit."
)

start_time = time.time()

while cap.isOpened():
  success, img = cap.read()
  if not success:
    print("Ignoring empty camera frame.")
    continue

  img = cv2.flip(img, 1)
  h, w, _ = img.shape

  # Convert OpenCV image to MediaPipe Image format
  mp_image = mp.Image(
      image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
  )
  timestamp_ms = int((time.time() - start_time) * 1000)

  detection_result = detector.detect_for_video(mp_image, timestamp_ms)

  length = 0
  vol_per = 0
  ratio_val = 0.0
  vol_bar = 420  # Default to empty bottom position

  if detection_result.hand_landmarks and not locked:
    for hand_landmarks in detection_result.hand_landmarks:
      # Convert all 21 landmarks to pixel coordinates
      pts = []
      for lm in hand_landmarks:
        pts.append((int(lm.x * w), int(lm.y * h)))

      # Draw full hand skeleton connections
      for connection in HAND_CONNECTIONS:
        pt1 = pts[connection[0]]
        pt2 = pts[connection[1]]
        cv2.line(img, pt1, pt2, (0, 255, 0), 2)

      # Draw all small landmark joints
      for pt in pts:
        cv2.circle(img, pt, 4, (0, 255, 0), cv2.FILLED)

      # Highlight Thumb tip (4) and Index tip (8) with larger circles and connecting line
      x1, y1 = pts[4]
      x2, y2 = pts[8]
      cv2.circle(img, (x1, y1), 10, (0, 255, 0), cv2.FILLED)
      cv2.circle(img, (x2, y2), 10, (0, 255, 0), cv2.FILLED)
      cv2.line(img, (x1, y1), (x2, y2), (0, 255, 0), 4)

      # Calculate distance between thumb and index
      length = math.hypot(x2 - x1, y2 - y1)
      ratio_val = round(length / 50.0, 2)

      if mode == "v":
        vol_bar = int(np.interp(length, [30, 200], [420, 100]))
        vol_per = int(np.interp(length, [30, 200], [0, 100]))

        if audio_available:
          vol = np.interp(length, [30, 200], [min_vol, max_vol])
          volume.SetMasterVolumeLevel(vol, None)

      elif mode == "z":
        if length > 160:
          pyautogui.hotkey("ctrl", "+")
        elif length < 50:
          pyautogui.hotkey("ctrl", "-")

  # --- UI Drawing ---
  # 1. Volume Bar Background Container
  cv2.rectangle(img, (30, 100), (70, 420), (30, 30, 30), cv2.FILLED)
  # 2. Filled Green Volume Bar
  cv2.rectangle(img, (30, vol_bar), (70, 420), (0, 255, 0), cv2.FILLED)
  # 3. Outer Border
  cv2.rectangle(img, (30, 100), (70, 420), (0, 255, 0), 3)

  # Text Overlays
  lock_status = "LOCKED" if locked else "ACTIVE - press SPACE to lock"
  status_color = (0, 0, 255) if locked else (0, 255, 0)

  cv2.putText(
      img, lock_status, (30, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, status_color, 2
  )
  cv2.putText(
      img,
      f"ratio: {ratio_val}",
      (100, 45),
      cv2.FONT_HERSHEY_SIMPLEX,
      0.7,
      (255, 255, 255),
      2,
  )

  if mode == "v":
    cv2.putText(
        img,
        f"{vol_per}%",
        (25, 460),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2,
    )

  cv2.imshow("Hand Tracking Controller", img)

  # Keyboard Controls
  key = cv2.waitKey(1) & 0xFF
  if key == ord("q"):
    break
  elif key == ord("m"):
    mode = "z" if mode == "v" else "v"
  elif key == ord(" "):
    locked = not locked

cap.release()
cv2.destroyAllWindows()
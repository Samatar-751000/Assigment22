import cv2
import mediapipe as mp
import time
from mediapipe.tasks import python
from mediapipe.tasks.python import vision


base_options = python.BaseOptions(model_asset_path='hand_landmarker.task')
options = vision.HandLandmarkerOptions(
    base_options=base_options,
    running_mode=vision.RunningMode.IMAGE,
    num_hands=2
)
detector = vision.HandLandmarker.create_from_options(options)

# Define hand connections manually for OpenCV drawing (MediaPipe Hands standard connections)
HAND_CONNECTIONS = [
    (0, 1), (1, 2), (2, 3), (3, 4),        # Thumb
    (0, 5), (5, 6), (6, 7), (7, 8),        # Index finger
    (5, 9), (9, 10), (10, 11), (11, 12),  # Middle finger
    (9, 13), (13, 14), (14, 15), (15, 16),# Ring finger
    (13, 17), (17, 18), (18, 19), (19, 20),# Pinky
    (0, 17)                               # Palm
]

# Use 0 for the default built-in webcam
cap = cv2.VideoCapture(0)

pTime = 0
cTime = 0

while True:
    success, img = cap.read()
    
    if not success:
        print("Ignoring empty camera frame.")
        break

    # Convert BGR to RGB
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    # Convert to MediaPipe Image format
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=imgRGB)
    
    # Detect hands using the new API
    results = detector.detect(mp_image)

    if results.hand_landmarks:
        for handLms in results.hand_landmarks:
            h, w, c = img.shape
            pixel_coords = []
            
            # Extract pixel coordinates for each landmark
            for lm in handLms:
                cx, cy = int(lm.x * w), int(lm.y * h)
                pixel_coords.append((cx, cy))
                # Draw landmark circles
                cv2.circle(img, (cx, cy), 5, (255, 0, 255), cv2.FILLED)

            # Draw skeleton connections using OpenCV lines
            for connection in HAND_CONNECTIONS:
                start_idx, end_idx = connection
                start_point = pixel_coords[start_idx]
                end_point = pixel_coords[end_idx]
                cv2.line(img, start_point, end_point, (0, 255, 0), 2)

    # Calculate FPS safely
    cTime = time.time()
    fps = 1 / (cTime - pTime) if (cTime - pTime) > 0 else 0
    pTime = cTime

    cv2.putText(
        img, 
        f"FPS: {int(fps)}", 
        (10, 70), 
        cv2.FONT_HERSHEY_PLAIN, 
        3, 
        (255, 0, 255), 
        3
    )

    cv2.imshow("Image", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
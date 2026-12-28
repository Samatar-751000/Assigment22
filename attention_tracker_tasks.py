import csv
import math
import os
import threading
import time
import urllib.request
from collections import deque
from datetime import datetime
from pathlib import Path

import cv2
import numpy as np
import mediapipe as mp

# =============================================================================
#  SETTINGS  (tweak these)
# =============================================================================
CAM_INDEX = 0
CAM_W, CAM_H = 640, 480
MIRROR = True                # selfie view
DISPLAY_SCALE = 0.9          # window size, also changes live with [ and ]

# Tolerances: how far you may turn before it counts as "looking away".
# Bigger number = more forgiving. (Also adjustable live with + / -)
YAW_TOL = 0.12               # left / right head turn
PITCH_TOL = 0.09             # up / down head tilt
GAZE_TOL = 0.15              # eyes drifting sideways
EAR_RATIO = 0.62             # eyes are "closed" below baseline * this

# Grace periods in seconds (condition must last this long to change state)
HOLD_FOCUSED = 0.35
HOLD_DISTRACTED = 1.2
HOLD_DROWSY = 1.5
HOLD_AWAY = 1.5

BUCKET_SEC = 5               # one point on the graph = this many seconds
MIN_GRAPH_SPAN = 300         # graph always shows at least 5 minutes of width
MAX_GRAPH_POINTS = 240       # long sessions get compressed to this many points
GOAL = 0.80                  # focus goal line (80 %)

ALERT_AFTER = 12.0           # seconds unfocused before the alert fires
ALERT_COOLDOWN = 20.0
CALIB_FRAMES = 45            # frames used for calibration

# =============================================================================
#  LAYOUT / THEME
# =============================================================================
W, H = 1200, 784
CAM_X, CAM_Y = 20, 80
RIGHT_PANEL = (680, 74, 1186, 566)
CAM_PANEL = (14, 74, 666, 566)
GRAPH_PANEL = (14, 580, 1186, 770)

GX0, GX1, GY0, GY1 = 70, 1166, 618, 708        # graph plot area
SY0, SY1 = 716, 730                            # state strip

GAUGE_C, GAUGE_R = (775, 186), 64
CHIP = (890, 112, 1170, 164)
CARD_W, CARD_H = 156, 72
CARD_XS = [692, 856, 1020]
CARD_YS = [300, 380]
BAR_POS = [(700, 500), (940, 500), (700, 540), (940, 540)]
BAR_W, BAR_H = 120, 8

# BGR colours
BG = (26, 17, 13)
GRID = (33, 24, 19)
PANEL = (38, 27, 21)
CARD = (50, 38, 29)
EDGE = (96, 74, 52)
TRACK = (66, 52, 42)
TEXT = (240, 235, 230)
DIM = (150, 138, 125)
CYAN = (255, 229, 0)
PINK = (150, 45, 255)
GREEN = (140, 255, 57)
AMBER = (0, 184, 255)
VIOLET = (255, 110, 170)
RED = (80, 60, 255)

FONT = cv2.FONT_HERSHEY_SIMPLEX
BIG = cv2.FONT_HERSHEY_DUPLEX
AA = cv2.LINE_AA

FOCUSED, DISTRACTED, DROWSY, AWAY = 0, 1, 2, 3
STATE_NAME = ["FOCUSED", "DISTRACTED", "DROWSY", "AWAY"]
STATE_COL = [GREEN, AMBER, VIOLET, RED]
HOLD = {FOCUSED: HOLD_FOCUSED, DISTRACTED: HOLD_DISTRACTED,
        DROWSY: HOLD_DROWSY, AWAY: HOLD_AWAY}

# Face mesh landmark indices
R_EYE = [33, 160, 158, 133, 153, 144]
L_EYE = [362, 385, 387, 263, 373, 380]
R_IRIS, L_IRIS = 468, 473

LOG_DIR = Path("attention_logs")
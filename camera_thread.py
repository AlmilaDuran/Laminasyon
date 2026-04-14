import threading
import time
import cv2
import numpy as np

from camera import get_camera
from encoder import get_encoder
from system_db import set_io, get_system_state

kernel = np.ones((5, 5), np.uint8)

PULSE_PER_METER = 7730

STATE_WAIT_PRODUCT = 0
STATE_WAIT_DISTANCE = 1


def trigger_do(index=1, pulse=0.1):
    def pulse_func():
        set_io(f"DO{index}", 1)
        time.sleep(pulse)
        set_io(f"DO{index}", 0)

    threading.Thread(target=pulse_func, daemon=True).start()


def camera_thread():

    cap = get_camera(8)
    if cap is None:
        return

    state = STATE_WAIT_PRODUCT
    last_trigger_encoder = 0

    system_armed = False
    product_in_frame = False

    print(" Kamera thread başladı")

    while True:
        ret, frame = cap.read()
        if not ret:
            continue

        h, w, _ = frame.shape

        y1 = int(h * 0.45)
        y2 = int(h * 0.55)

        roi = frame[y1:y2, 0:w]

        # BLACK
        gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
        gray = cv2.GaussianBlur(gray, (7, 7), 0)

        _, mask_black = cv2.threshold(gray, 50, 255, cv2.THRESH_BINARY_INV)
        mask_black = cv2.morphologyEx(mask_black, cv2.MORPH_OPEN, kernel)
        mask_black = cv2.morphologyEx(mask_black, cv2.MORPH_CLOSE, kernel)

        detected_black = cv2.countNonZero(mask_black) > 4000

        # YELLOW
        hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
        mask_yellow = cv2.inRange(hsv, (15, 40, 120), (40, 255, 255))

        detected_yellow = cv2.countNonZero(mask_yellow) > 500

        # ÜRÜN SEÇİMİ
        state_db = get_system_state()
        urun = state_db[0] if state_db else None

        if urun == "11644":
            detected = detected_black
        elif urun == "73101":
            detected = detected_yellow
        else:
            detected = False

        current_encoder = get_encoder()

        if not detected:
            system_armed = True

        if state == STATE_WAIT_PRODUCT:

            if detected and system_armed and not product_in_frame:
                print(f" TETİK ({urun})")

                trigger_do(1)

                last_trigger_encoder = current_encoder
                product_in_frame = True
                state = STATE_WAIT_DISTANCE

        elif state == STATE_WAIT_DISTANCE:

            if not detected:
                product_in_frame = False

            if abs(current_encoder - last_trigger_encoder) >= PULSE_PER_METER:
                state = STATE_WAIT_PRODUCT

        time.sleep(0.01)


def start_camera():
    threading.Thread(target=camera_thread, daemon=True).start()
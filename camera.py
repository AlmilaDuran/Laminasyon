import cv2
import platform

# =========================
# KAMERA AL (LINUX + WINDOWS)
# =========================
def get_camera(index=8):

    system = platform.system()

    if system == "Windows":
        cap = cv2.VideoCapture(index, cv2.CAP_DSHOW)
    else:
        cap = cv2.VideoCapture(index)  # Linux

    if not cap.isOpened():
        print(f" Kamera açılamadı (index {index})")
        return None

    print(f" Kamera hazır (index {index})")
    return cap


# =========================
# TEST
# =========================
if __name__ == "__main__":

    cap = get_camera(8)

    if cap is None:
        exit()

    while True:
        ret, frame = cap.read()

        if not ret:
            print(" Frame alınamadı")
            break

        cv2.imshow("Kamera Test", frame)

        if cv2.waitKey(1) == 27:
            break

    cap.release()
    cv2.destroyAllWindows()
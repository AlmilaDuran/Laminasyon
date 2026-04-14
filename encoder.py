import json
import websocket
import threading
import time

current_encoder = 0
last_valid_encoder = 0

current_speed = 0.0  


# =========================
# MESAJ GELİNCE
# =========================
def on_message(ws, message):
    global current_encoder, last_valid_encoder, current_speed

    if not message:
        return

    try:
        data = json.loads(message)
    except:
        return

    # =========================
    # ENCODER
    # =========================
    val = data.get("conveyor_encoder_pos", None)

    if val is not None:
        try:
            val = int(val)

            if val < last_valid_encoder:
                print("Encoder reset")

            current_encoder = val
            last_valid_encoder = val

        except:
            pass

    # =========================
    # SPEED
    # =========================
    speed = data.get("conveyor_speed", None)

    if speed is not None:
        try:
            current_speed = float(speed)
        except:
            pass


# =========================
# BAĞLANTI
# =========================
def start_encoder():

    def run():
        while True:
            try:
                print("Encoder bağlanıyor...")

                ws = websocket.WebSocketApp(
                    "ws://192.168.57.2:9999/",
                    on_message=on_message
                )

                ws.run_forever()

            except Exception as e:
                print(" Encoder bağlantı hatası:", e)

            print(" Tekrar bağlanıyor...")
            time.sleep(1)

    threading.Thread(target=run, daemon=True).start()


# =========================
# GÜVENLİ OKUMA
# =========================
def get_encoder():
    global current_encoder, last_valid_encoder

    if current_encoder == 0:
        return last_valid_encoder

    return current_encoder


# =========================
# SPEED OKUMA
# =========================
def get_speed():
    return current_speed
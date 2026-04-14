import sys
sys.path.append("/home/developer/fairino-python-sdk-main/linux")

import threading
import requests
import time

from system_db import init_db
from robot_control import robot_loop, set_robot
from program_control import program_loop, set_robot as set_program_robot
from encoder import start_encoder
from camera_thread import start_camera
from fairino import Robot

from point_manager import set_robot as set_point_robot


session = requests.Session()

def fairino_init():
    try:
        print("Login...")

        session.post(
            "http://192.168.57.2/action/login",
            data={"username": "admin", "password": "123"}
        )

        session.post(
            "http://192.168.57.2/action/get",
            json={
                "cmd": "robottype_password",
                "data": {"password": "123"}
            }
        )

        print(" Sistem hazır!")

    except Exception as e:
        print(" Init hata:", e)


# =========================
# MAIN
# =========================

init_db()


fairino_init()
time.sleep(2)


robot = Robot.RPC('192.168.57.2')

robot.ResetAllError()
robot.RobotEnable(1)
robot.Mode(0)


set_robot(robot)
set_program_robot(robot)


set_point_robot(robot)


threading.Thread(target=robot_loop, daemon=True).start()
threading.Thread(target=program_loop, daemon=True).start()


start_encoder()
start_camera()

from ui import start_ui
start_ui()
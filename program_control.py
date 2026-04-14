import time
from system_db import get_system_state

robot = None
last_urun = None


def set_robot(r):
    global robot
    robot = r


def run_program(urun):
    if robot is None:
        return

    try:
        if urun == "11644":
            path = "/fruser/siyah.lua"
        elif urun == "73101":
            path = "/fruser/yellow.lua"
        else:
            return

        print(f" Program yükleniyor: {path}")

        robot.ProgramStop()
        time.sleep(0.2)

        robot.ProgramLoad(path)
        time.sleep(0.2)

        robot.ProgramRun()

        print(" Program çalıştı")

    except Exception as e:
        print(" Program hata:", e)


def program_loop():
    global last_urun

    while True:
        try:
            state = get_system_state()

            if state:
                urun = state[0]

                if urun != last_urun:
                    print(f" Ürün değişti: {urun}")
                    run_program(urun)
                    last_urun = urun

        except Exception as e:
            print("Program loop hata:", e)

        time.sleep(0.2)
from system_db import get_panel
import time

robot = None

last_do = {}
last_ao = {}


def set_robot(r):
    global robot
    robot = r
    print(" Robot bağlandı")


def sync_db_to_robot():
    if robot is None:
        return

    rows = get_panel()

    for row in rows:
        do_name = row[1]
        do_val  = row[2]

        ao_name = row[3]
        ao_val  = row[4]

        # DO
        if do_name:
            try:
                i = int(do_name.replace("DO", ""))
                val = int(do_val)

                if last_do.get(i) != val:
                    robot.SetDO(i, val)
                    print(f"⚡ DO{i} -> {val}")
                    last_do[i] = val

            except:
                pass

        # AO
        if ao_name:
            try:
                if ao_val == "" or ao_val is None:
                    continue

                i = int(ao_name.replace("AO", ""))
                val = float(ao_val)

                if last_ao.get(i) != val:
                    robot.SetAO(i, val)
                    print(f" AO{i} -> {val}")
                    last_ao[i] = val

            except:
                pass


def robot_loop():
    while True:
        sync_db_to_robot()
        time.sleep(0.1)
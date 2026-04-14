import sqlite3
from datetime import datetime

DB_NAME = "system.db"


# =========================
# TIME
# =========================
def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# =========================
# INIT DB
# =========================
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS io_panel (
        id INTEGER PRIMARY KEY,
        do_name TEXT,
        do_value INTEGER,
        ao_name TEXT,
        ao_value REAL,
        di_name TEXT,
        di_value INTEGER,
        updated_at TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS system_state (
        id INTEGER PRIMARY KEY,
        urun TEXT,
        hiz REAL,
        updated_at TEXT
    )
    """)

    # 16 satır oluştur
    for i in range(16):
        if i < 2:
            ao_name = f"AO{i}"
            ao_value = 0
        else:
            ao_name = ""
            ao_value = ""

        cur.execute("""
        INSERT OR IGNORE INTO io_panel
        (id, do_name, do_value, ao_name, ao_value, di_name, di_value, updated_at)
        VALUES (?, ?, 0, ?, ?, ?, 0, ?)
        """, (
            i+1,
            f"DO{i}",
            ao_name,
            ao_value,
            f"DI{i}",
            now()
        ))

    cur.execute("""
    INSERT OR IGNORE INTO system_state (id, urun, hiz, updated_at)
    VALUES (1, '', 0, ?)
    """, (now(),))

    conn.commit()
    conn.close()


# =========================
# WRITE - IO
# =========================
def set_do(i, val):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("UPDATE io_panel SET do_value=?, updated_at=? WHERE id=?",
                (int(val), now(), i+1))
    conn.commit()
    conn.close()


def set_ao(i, val):
    if i > 1:
        print(" SADECE AO0 ve AO1 VAR")
        return

    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("UPDATE io_panel SET ao_value=?, updated_at=? WHERE id=?",
                (float(val), now(), i+1))
    conn.commit()
    conn.close()


def set_di(i, val):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("UPDATE io_panel SET di_value=?, updated_at=? WHERE id=?",
                (int(val), now(), i+1))
    conn.commit()
    conn.close()


# =========================
# GENEL IO
# =========================
def set_io(io_name, value):
    io_name = io_name.upper()

    try:
        if io_name.startswith("DO"):
            index = int(io_name.replace("DO", ""))
            set_do(index, value)

        elif io_name.startswith("AO"):
            index = int(io_name.replace("AO", ""))

            if index > 1:
                print(" SADECE AO0 ve AO1 VAR")
                return

            set_ao(index, value)

        elif io_name.startswith("DI"):
            index = int(io_name.replace("DI", ""))
            set_di(index, value)

        else:
            print(" Geçersiz IO")

    except:
        print(" IO parse hatası")


# =========================
# SYSTEM
# =========================
def set_urun(urun):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("UPDATE system_state SET urun=?, updated_at=? WHERE id=1",
                (urun, now()))
    conn.commit()
    conn.close()


def set_hiz(hiz):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("UPDATE system_state SET hiz=?, updated_at=? WHERE id=1",
                (float(hiz), now()))
    conn.commit()
    conn.close()


# =========================
# READ
# =========================
def get_panel():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("SELECT * FROM io_panel ORDER BY id")
    rows = cur.fetchall()
    conn.close()
    return rows



def get_system_state():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("SELECT urun, hiz FROM system_state WHERE id=1")
    row = cur.fetchone()

    conn.close()
    return row
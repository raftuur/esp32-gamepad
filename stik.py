import serial
import serial.tools.list_ports
import keyboard


ports = list(serial.tools.list_ports.comports())

if not ports:
    print("ESP32 tidak ditemukan!")
    input("Tekan Enter untuk keluar...")
    exit()

PORT = ports[0].device

print("ESP32 ditemukan di:", PORT)

ser = serial.Serial(PORT, 115200, timeout=1)


PETA = {

    
    "ATAS": "up",
    "BAWAH": "down",
    "KIRI": "left",
    "KANAN": "right",

    "KIRI_ATAS": ["left", "up"],
    "KANAN_ATAS": ["right", "up"],
    "KIRI_BAWAH": ["left", "down"],
    "KANAN_BAWAH": ["right", "down"],

    # Tombol fisik
    "X": "up",      # atas
    "Y": "left",    # kiri
    "A": "right",   # kanan
    "B": "down",    # bawah

    # Tombol joystick ditekan
    "TOMBOL": "space"
}

print("Stik aktif...")
print("Tekan ESC untuk keluar.\n")

try:

    while True:

        if keyboard.is_pressed("esc"):
            break

        data = ser.readline().decode(errors="ignore").strip()

        if not data:
            continue

        print(data)

        # Tombol ditekan
        if data.endswith("_TEKAN"):

            tombol = data.replace("_TEKAN", "")

            if tombol in PETA:

                aksi = PETA[tombol]

                if isinstance(aksi, list):
                    for tombolKeyboard in aksi:
                        keyboard.press(tombolKeyboard)
                else:
                    keyboard.press(aksi)

        # Tombol dilepas
        elif data.endswith("_LEPAS"):

            tombol = data.replace("_LEPAS", "")

            if tombol in PETA:

                aksi = PETA[tombol]

                if isinstance(aksi, list):
                    for tombolKeyboard in aksi:
                        keyboard.release(tombolKeyboard)
                else:
                    keyboard.release(aksi)

finally:

    # Lepas semua tombol yang mungkin masih tertahan
    for tombol in [
        "up", "down", "left", "right", "space"
    ]:
        keyboard.release(tombol)

    ser.close()

    print("Program ditutup.")
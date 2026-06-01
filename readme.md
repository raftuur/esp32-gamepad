# ESP32 Gamepad

Gamepad ESP32 yang mengubah input joystick dan tombol menjadi input keyboard di Windows.

## Fitur

- Joystick arah
- Tombol X, Y, A, B
- Auto detect COM port
- Bisa diubah menjadi EXE

## Install

```bash
pip install pyserial keyboard
```

## Jalankan

```bash
python stik.py
```

## Build EXE

```bash
pyinstaller --onefile stik.py
```
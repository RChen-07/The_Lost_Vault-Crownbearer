import ctypes
import sys
import time

u = ctypes.windll.user32
VK = {
    "w": 0x57, "a": 0x41, "s": 0x53, "d": 0x44, "e": 0x45, "q": 0x51,
    "k": 0x4B, "i": 0x49, "c": 0x43, "j": 0x4A, "v": 0x56, "g": 0x47,
    "u": 0x55, "t": 0x54, "m": 0x4D, "tab": 0x09, "esc": 0x1B,
    "enter": 0x0D, "space": 0x20, "shift": 0xA0, "up": 0x26, "down": 0x28,
    "left": 0x25, "right": 0x27,
    "1": 0x31, "2": 0x32, "3": 0x33, "4": 0x34, "5": 0x35,
    "6": 0x36, "7": 0x37, "8": 0x38, "9": 0x39, "0": 0x30,
}
for ch in "abcdefghijklmnopqrstuvwxyz":
    VK.setdefault(ch, ord(ch.upper()))

for part in sys.argv[1:]:
    name, _, ms = part.partition(":")
    vk = VK[name.lower()]
    sc = u.MapVirtualKeyW(vk, 0)
    hold = int(ms) if ms else 80
    u.keybd_event(vk, sc, 0, 0)
    time.sleep(hold / 1000.0)
    u.keybd_event(vk, sc, 2, 0)
    time.sleep(0.12)

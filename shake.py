'''from pynput import mouse
import time
from alert import send_alert

positions = []

def on_move(x, y):
    positions.append((x, time.time()))
    if len(positions) > 8:
        positions.pop(0)

    if len(positions) >= 6:
        dx = abs(positions[-1][0] - positions[0][0])
        if dx > 500:
            send_alert("Mouse Shake")
            positions.clear()

def start_shake_listener():
    listener = mouse.Listener(on_move=on_move)
    listener.start()'''
    
    
from pynput import mouse
import time
from alert import send_alert

positions = []

def on_move(x, y):
    positions.append((x, time.time()))
    if len(positions) > 8:
        positions.pop(0)

    if len(positions) >= 6:
        dx = abs(positions[-1][0] - positions[0][0])
        print("🖱 Mouse movement:", dx)

        if dx > 400:
            print("🟡 SHAKE DETECTED")
            send_alert("Mouse Shake")
            positions.clear()

def start_shake_listener():
    listener = mouse.Listener(on_move=on_move)
    listener.start()


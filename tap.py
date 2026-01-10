'''from pynput import keyboard
import time
from alert import send_alert

tap_times = []

def on_press(key):
    try:
        if key == keyboard.Key.space:
            tap_times.append(time.time())
            if len(tap_times) > 4:
                tap_times.pop(0)

            if len(tap_times) == 4 and tap_times[-1] - tap_times[0] < 2:
                send_alert("4x Space Tap")
                tap_times.clear()
    except:
        pass

def start_tap_listener():
    listener = keyboard.Listener(on_press=on_press)
    listener.start()'''
    
    
from pynput import keyboard
import time
from alert import send_alert

tap_times = []

def on_press(key):
    try:
        if key == keyboard.Key.space:
            tap_times.append(time.time())
            print("⌨ SPACE pressed")

            if len(tap_times) > 4:
                tap_times.pop(0)

            if len(tap_times) == 4 and tap_times[-1] - tap_times[0] < 2:
                print("🟡 4-TAP DETECTED")
                send_alert("4x Space Tap")
                tap_times.clear()
    except:
        pass

def start_tap_listener():
    listener = keyboard.Listener(on_press=on_press)
    listener.start()


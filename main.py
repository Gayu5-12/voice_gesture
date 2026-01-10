import threading
from emergency_voice import voice_listener
from shake import start_shake_listener
from tap import start_tap_listener


def voice_thread():
    while True:
        voice_listener()


print("🟢 Emergency System ACTIVE")
print("Voice | Shake | 4-Tap enabled")

# start shake + tap listeners
start_shake_listener()
start_tap_listener()

# run voice in background
threading.Thread(target=voice_thread, daemon=True).start()

# keep program alive
while True:
    pass

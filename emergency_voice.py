'''import speech_recognition as sr
import geocoder
from twilio.rest import Client

# Twilio details (replace with your own)
ACCOUNT_SID = "AC23d9af9916634efabebc3e5438f5472c"
AUTH_TOKEN = "6b5e8365c1e29bce3b518884ea65b919"
FROM_NUMBER = "+19853048651"
TO_NUMBER = "+919865779903"

client = Client(ACCOUNT_SID, AUTH_TOKEN)

def send_alert():
    location = geocoder.ip('me')
    lat, lng = location.latlng

    maps_link = f"https://www.google.com/maps?q={lat},{lng}"

    msg = (
        "🚨 EMERGENCY ALERT!\n"
        f"📍 Location: {maps_link}\n"
        "Please help immediately!"
    )

    client.messages.create(
        body=msg,
        from_=FROM_NUMBER,
        to=TO_NUMBER
    )

def listen_for_help():
    r = sr.Recognizer()
    r.energy_threshold = 300
    r.pause_threshold = 0.8

    with sr.Microphone() as source:
        print("Calibrating microphone... Please stay silent")
        r.adjust_for_ambient_noise(source, duration=2)
        print("Listening... Say 'help' clearly")
        audio = r.listen(source, timeout=5)

    try:
        text = r.recognize_google(audio).lower()
        print("Heard:", text)

        if "help" in text or "emergency" in text:
            send_alert()
            print("🚨 Alert Sent!")

    except sr.UnknownValueError:
        print("❌ Could not understand. Try again slowly.")
    except sr.RequestError:
        print("❌ Internet issue with speech service")


while True:
    listen_for_help()'''
    
    
import speech_recognition as sr
from alert import send_alert


def voice_listener():
    r = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("🎤 Listening for voice... (say: help / emergency)")
            
            # reduces background noise
            r.adjust_for_ambient_noise(source, duration=0.6)

            # avoid hanging forever
            audio = r.listen(source, timeout=5, phrase_time_limit=5)

        try:
            text = r.recognize_google(audio).lower()
            print("Heard:", text)

            if "help" in text or "emergency" in text:
                print("🟡 VOICE TRIGGER DETECTED")
                send_alert("Voice")

        except sr.UnknownValueError:
            # speech not recognized — ignore
            print("⚠️ Could not understand speech")

        except sr.RequestError as e:
            print("Speech service error:", e)

    except sr.WaitTimeoutError:
        # No speech heard in 5 sec — just continue loop
        print("⌛ Listening timeout, retrying...")

    except Exception as e:
        print("Voice error:", e)

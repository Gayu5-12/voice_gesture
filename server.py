'''from flask import Flask, render_template, jsonify
from alert import send_alert
import threading

app = Flask(__name__)
logs = []  # Keep alert logs

def log_alert(message):
    logs.append(message)
    if len(logs) > 20:  # keep last 20 logs
        logs.pop(0)

@app.route("/")
def home():
    return render_template("index.html", logs=logs)

@app.route("/trigger_alert/<trigger>")
def trigger_alert(trigger):
    send_alert(trigger)
    log_alert(f"🚨 Alert triggered via {trigger}")
    return jsonify({"status": "success", "trigger": trigger})

# Optional: run your existing listeners in background
def start_listeners():
    from main import start_all_listeners  # wrap your main.py listeners in a function
    start_all_listeners()

if __name__ == "__main__":
    #t = threading.Thread(target=start_listeners)
    #t.daemon = True
    #t.start()
    app.run(debug=True)'''
    
'''from flask import Flask, render_template
from alert import trigger_call
from email_alert import send_email
import time
from flask import request

app = Flask(__name__)

COOLDOWN_SECONDS = 180  # 3 minutes
last_alert_time = 0

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/trigger_alert/<trigger>")
def trigger_alert(trigger):
    global last_alert_time

    now = time.time()
    if now - last_alert_time < COOLDOWN_SECONDS:
        print("⏳ Alert blocked (cooldown active)")
        return {"status": "cooldown"}, 200

    last_alert_time = now
    print("🚨 ALERT TRIGGERED 🚨")
    print("Trigger type:", trigger)

    handle_trigger(trigger)
    return {"status": "sent"}, 200
def handle_trigger(trigger):
    if trigger == "Voice":
        make_call()
        send_email(trigger)

    elif trigger == "SpaceTap":
        make_call()

    elif trigger == "MouseShake":
        send_email(trigger)
def make_call():
    trigger_call()

if __name__ == "__main__":
    app.run(debug=True)
    
@app.route("/trigger_alert/<trigger>")
def trigger_alert(trigger):
    location = request.args.get("loc", "Not available")
    send_email(trigger, location)
    make_call()   # call function
    return "OK" '''
    
    
    
    
from flask import Flask, render_template, request
from email_alert import send_email
from alert import trigger_call
import time

app = Flask(__name__)

COOLDOWN = 180
last_alert = 0

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/trigger_alert/<trigger>")
def trigger_alert(trigger):
    location = request.args.get("loc", "Not available")
    send_email(trigger, location)
    trigger_call(trigger, location)
    return "OK"


    if now - last_alert < COOLDOWN:
        return "Cooldown active"

    last_alert = now
    location = request.args.get("loc","Not available")

    print("🚨 ALERT TRIGGERED:", trigger)
    send_email(trigger, location)
    #trigger_call()
    trigger_call(trigger, location)

    return "OK"

if __name__ == "__main__":
    app.run(debug=True)

    


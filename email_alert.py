'''import smtplib
import socket
import platform
from email.message import EmailMessage
from datetime import datetime

# =========================
# EMAIL CONFIG
# =========================
EMAIL_SENDER = "gayathridevi.2312@gmail.com"
EMAIL_PASSWORD = "upcx kptj epgl ohen"   # Gmail App Password
EMAIL_RECEIVER = "rajeswarikrishnan6@gmail.com"

# =========================
# COLLECT DEVICE + NETWORK DETAILS
# =========================
def get_system_details(trigger):
    try:
        hostname = socket.gethostname()
        ip_address = socket.gethostbyname(hostname)
    except:
        ip_address = "Unavailable"

    device = f"{platform.system()} {platform.release()}"

    return f"""
🚨 EMERGENCY ALERT 🚨

Trigger Type : {trigger}
Date & Time  : {datetime.now().strftime("%d %b %Y, %I:%M %p")}
Device       : {device}
IP Address   : {ip_address}

This alert was generated automatically.
Immediate attention is required.

Please check email details and take action.

— Automated Safety System
"""

# =========================
# SEND EMAIL FUNCTION
# =========================
def send_email(trigger):
    msg = EmailMessage()
    msg["Subject"] = "🚨 EMERGENCY ALERT"
    msg["From"] = EMAIL_SENDER
    msg["To"] = EMAIL_RECEIVER

    body = get_system_details(trigger)
    msg.set_content(body)

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(EMAIL_SENDER, EMAIL_PASSWORD)
            server.send_message(msg)

        print("📧 Email sent successfully")

    except Exception as e:
        print("❌ Email failed:", e)'''
        
        
import smtplib
import socket
import platform
from email.message import EmailMessage
from datetime import datetime

EMAIL_SENDER = "gayathridevi.2312@gmail.com"
EMAIL_PASSWORD = "upcx kptj epgl ohen"
EMAIL_RECEIVER = "rajeswarikrishnan6@gmail.com"

def send_email(trigger, location):
    hostname = socket.gethostname()
    try:
        ip = socket.gethostbyname(hostname)
    except:
        ip = "Unavailable"

    device = f"{platform.system()} {platform.release()}"

    msg = EmailMessage()
    msg["Subject"] = "🚨 EMERGENCY ALERT"
    msg["From"] = EMAIL_SENDER
    msg["To"] = EMAIL_RECEIVER

    msg.set_content(f"""
🚨 EMERGENCY ALERT 🚨

Trigger : {trigger}
Time    : {datetime.now().strftime("%d %b %Y, %I:%M %p")}
Device  : {device}
IP      : {ip}
Location: {location}

Immediate attention required.
""")

    with smtplib.SMTP_SSL("smtp.gmail.com",465) as server:
        server.login(EMAIL_SENDER,EMAIL_PASSWORD)
        server.send_message(msg)

    print("📧 Email sent successfully")



from datetime import datetime
import platform
import socket


def trigger_call(trigger, location="Not available"):
    """
    Simulates an emergency call alert.
    In real-world use, this would connect to a telecom API.
    """

    # Collect system details
    hostname = socket.gethostname()
    try:
        ip_address = socket.gethostbyname(hostname)
    except:
        ip_address = "Unavailable"

    device = f"{platform.system()} {platform.release()}"
    time_now = datetime.now().strftime("%d %b %Y, %I:%M %p")

    # Simulated call output
    print("\n📞 ===============================")
    print("📞 EMERGENCY CALL INITIATED")
    print("📞 ===============================\n")

    print("📢 Automated Voice Message:")
    print("“This is an emergency alert.")
    print("The user may be in danger.")
    print("Please check your email immediately for full details.”\n")

    print("📋 CALL METADATA")
    print("-------------------------------")
    print(f"Trigger Type : {trigger}")
    print(f"Time         : {time_now}")
    print(f"Device       : {device}")
    print(f"IP Address   : {ip_address}")
    print(f"Location     : {location}")
    print("-------------------------------\n")

    print("✅ Call alert simulation completed\n")

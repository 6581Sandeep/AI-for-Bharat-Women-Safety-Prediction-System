# -*- coding: utf-8 -*-
import requests
import urllib3
import os
from dotenv import load_dotenv

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
load_dotenv()

API_KEY = os.getenv("SMSLOCAL_API_KEY") or "1c1139abe2a1b0dc429c947f170f59cb"  # your actual key
SENDER_ID = os.getenv("SMSLOCAL_SENDER_ID") or "ALERTS"
ROUTE = os.getenv("SMSLOCAL_ROUTE") or "trans1"          # or "Transactional" depending on your plan
DLT_TEMPLATE_ID = os.getenv("SMSLOCAL_TEMPLATE_ID") or "" # optional if not using DLT

def send_sms_alert(phone_number, message):
    url = "https://app.smslocal.in/api/smsapi"
    params = {
        "key": "1c1139abe2a1b0dc429c947f170f59cb",  # 🔑 Your actual API key
        "route": "1",                               # ✅ Fixed comma issue
        "sender": "TESTIN",                         # Use your approved sender ID
        "number": phone_number,
        "sms": message,
        "templateid": "1234567890123456789"         # Replace with your real DLT template ID
    }    


    try:
        response = requests.get(url, params=params, verify=False)
        print("✅ Request sent successfully!")
        print("Response:", response.text)
    except requests.exceptions.RequestException as e:
        print("❌ Connection error:", e)

if __name__ == "__main__":
    send_sms_alert("917717452428", "Unsafe area detected near your location! Stay alert.")

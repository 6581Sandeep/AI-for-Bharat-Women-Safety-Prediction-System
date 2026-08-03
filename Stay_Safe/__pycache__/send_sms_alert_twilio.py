import os
from twilio.rest import Client
from dotenv import load_dotenv

# ✅ Load environment variables from .env
load_dotenv()

# Get credentials from environment variables
ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER")

def send_personalized_alert(user_name, contact_number, latitude, longitude):
    """
    Sends a personalized SMS alert with the user's name and unsafe location.
    """
    try:
        client = Client(ACCOUNT_SID, AUTH_TOKEN)

        # Create Google Maps link for location
        maps_link = f"https://www.google.com/maps?q={latitude},{longitude}"

        # Create personalized message
        message_body = (
            f"🚨 Safety Alert!\n\n"
            f"{user_name} might be in an unsafe area.\n"
            f"Location: {maps_link}\n\n"
            f"Please check in and ensure they're safe."
        )

        # Send SMS
        message = client.messages.create(
            body=message_body,
            from_=TWILIO_PHONE_NUMBER,
            to=contact_number
        )

        print(f"✅ Sent to {contact_number} | SID: {message.sid}")
        return message.sid

    except Exception as e:
        print(f"❌ Failed to send to {contact_number}: {e}")
        return None

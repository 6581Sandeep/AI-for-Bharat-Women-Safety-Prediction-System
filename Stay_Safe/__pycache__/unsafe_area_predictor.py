# =====================================================
# 🚨 Delhi Unsafe Area Predictor - SMS Alert Test Mode
# =====================================================

from send_sms_alert_twilio import send_bulk_alerts

def predict_unsafe_area(lat, lon):
    # ⚠️ Force alert for testing
    print(f"⚠️ Simulating unsafe zone at ({lat}, {lon})...")
    send_bulk_alerts("⚠️ Unsafe area detected near your location! Stay alert.")

if __name__ == "__main__":
    # Test run - this should trigger an SMS alert
    predict_unsafe_area(28.6139, 77.2090)

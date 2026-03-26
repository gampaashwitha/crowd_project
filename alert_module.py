import cv2

def show_alert(frame, location="Public Area Surveillance Zone"):
    alert_message = "⚠️ EMERGENCY ALERT: High crowd panic detected"
    location_message = f"Location: {location}"

    cv2.putText(frame, alert_message,
                (20, 170),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                (0, 0, 255),
                3)

    cv2.putText(frame, location_message,
                (20, 205),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 0, 255),
                2)

    print("🚨 EMERGENCY ALERT: Dangerous crowd detected")
    print(f"📍 Location: {location}")
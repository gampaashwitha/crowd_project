# =====================================================
# FINAL SYSTEM: CROWD BEHAVIOR + EMAIL ALERT NOTIFICATION
# =====================================================

from ultralytics import YOLO
from deepface import DeepFace
import cv2
from datetime import datetime
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# -----------------------------------------------------
# EMAIL ALERT FUNCTION (POLICE / AUTHORITIES)
# -----------------------------------------------------
def send_email_alert(people_count, emotion):
    sender_email = "gampaashwitha@gmail.com"       # YOUR EMAIL
    receiver_email = "polavaishnavi249@gmail.com"        # POLICE / AUTHORITY EMAIL
    password = "skxqnjjxrewzkdwy"                    # Gmail App Password

    subject = "🚨 EMERGENCY CROWD ALERT – IMMEDIATE ACTION REQUIRED"

    body = f"""
    EMERGENCY ALERT NOTIFICATION

    Dangerous crowd situation detected.

    Crowd Count       : {people_count}
    Dominant Emotion  : {emotion}
    Risk Level        : DANGEROUS

    Location          : Public Surveillance Area
    Time              : {datetime.now()}

    Immediate police / authority intervention required.
    """

    msg = MIMEMultipart()
    msg["From"] = sender_email
    msg["To"] = receiver_email
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, password)
        server.send_message(msg)
        server.quit()
        print("📧 Email alert sent to authorities")
    except Exception as e:
        print("Email alert failed:", e)

# -----------------------------------------------------
# LOAD YOLO MODEL
# -----------------------------------------------------
model = YOLO("yolov8n.pt")

# -----------------------------------------------------
# OPEN LAPTOP CAMERA
# -----------------------------------------------------
cap = cv2.VideoCapture(0)

print("Crowd monitoring system started... Press Q to exit")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # ==========================================
    # STEP 1: CROWD COUNT
    # ==========================================
    results = model(frame)
    people_count = 0

    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            if model.names[cls] == "person":
                people_count += 1

    # ==========================================
    # STEP 2: FACIAL EMOTION DETECTION
    # ==========================================
    dominant_emotion = "unknown"

    try:
        analysis = DeepFace.analyze(
            frame,
            actions=['emotion'],
            enforce_detection=False
        )
        dominant_emotion = analysis[0]['dominant_emotion']
    except:
        pass

    # ==========================================
    # STEP 3: RISK ANALYSIS
    # ==========================================
    alert_message = ""

    if people_count <= 1:
        risk = "SAFE"
        color = (0, 255, 0)

    elif people_count <= 2:
        risk = "WARNING"
        color = (0, 255, 255)

    else:
        if dominant_emotion in ["fear", "angry", "sad"]:
            risk = "DANGEROUS"
            color = (0, 0, 255)
            alert_message = "⚠️ EMERGENCY ALERT: POLICE NOTIFIED"
        else:
            risk = "WARNING"
            color = (0, 255, 255)

    # ==========================================
    # STEP 4: DISPLAY ON SCREEN
    # ==========================================
    cv2.putText(frame, f"People Count: {people_count}",
                (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1,
                (255, 255, 255), 2)

    cv2.putText(frame, f"Emotion: {dominant_emotion}",
                (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 1,
                (255, 255, 255), 2)

    cv2.putText(frame, f"Risk Level: {risk}",
                (20, 120), cv2.FONT_HERSHEY_SIMPLEX, 1,
                color, 3)

    # ==========================================
    # STEP 5: ALERT NOTIFICATION (EMAIL + LOG)
    # ==========================================
    if risk == "DANGEROUS":
        # Show alert on screen
        cv2.putText(frame, alert_message,
                    (20, 170),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.9,
                    (0, 0, 255),
                    3)

        # Print alert in terminal
        print("🚨 EMERGENCY ALERT: Police / authorities notified")

        # Save alert log
        with open("alerts.log", "a") as f:
            f.write(f"{datetime.now()} - Emergency alert sent to authorities\n")

        # Send email alert
        send_email_alert(people_count, dominant_emotion)

    # ==========================================
    # SHOW CAMERA WINDOW
    # ==========================================
    cv2.imshow("Crowd Behavior Analysis System", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# -----------------------------------------------------
# RELEASE RESOURCES
# -----------------------------------------------------
cap.release()
cv2.destroyAllWindows()
print("System stopped")
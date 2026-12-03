
import cv2
import face_recognition
import numpy as np
from datetime import datetime

from db import get_conn, load_students

# Load enrolled students
students = load_students()

known_encodings = []
known_names = []
known_rolls = []
student_ids = []

for sid, name, roll, encodings in students:

    for encoding in encodings:
        known_encodings.append(encoding)
        known_names.append(name)
        known_rolls.append(roll)
        student_ids.append(sid)

print("Loaded students:", len(students))

if len(known_encodings) == 0:
    print("No enrolled students found!")
    exit()

# Open webcam
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Camera could not be opened!")
    exit()

print("FaceMark started!")
print("Press Q to quit.")

while True:

    ret, frame = camera.read()

    if not ret:
        print("Camera reading error!")
        break

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    locations = face_recognition.face_locations(rgb)
    encodings = face_recognition.face_encodings(rgb, locations)

    for face_encoding, location in zip(encodings, locations):

        distances = face_recognition.face_distance(
            known_encodings, face_encoding
        )

        best_match = np.argmin(distances)

        top, right, bottom, left = location

        if distances[best_match] < 0.50:

            name = known_names[best_match]
            roll = known_rolls[best_match]
            sid = student_ids[best_match]

            now = datetime.now()
            today = now.strftime("%Y-%m-%d")
            current_time = now.strftime("%H:%M:%S")

            # Save attendance
            with get_conn() as conn:
                conn.execute("""
                    INSERT OR IGNORE INTO attendance
                    (student_id, date, time, confidence)
                    VALUES (?, ?, ?, ?)
                """, (
                    sid,
                    today,
                    current_time,
                    float(1 - distances[best_match])
                ))

            label = name + " - " + roll
            color = (0, 255, 0)

        else:
            label = "Unknown"
            color = (0, 0, 255)

        cv2.rectangle(
            frame,
            (left, top),
            (right, bottom),
            color,
            2
        )

        cv2.putText(
            frame,
            label,
            (left, top - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            color,
            2
        )

    cv2.imshow("FaceMark Attendance", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()

print("FaceMark attendance system closed.")

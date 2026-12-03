"""enroll.py - register a student's face.

Run:  python enroll.py
Controls in the camera window:
    SPACE = capture a photo (only when exactly one face is visible)
    Q     = finish and save
"""
import cv2
import face_recognition

from db import init_db, add_student

TARGET = 8        # photos to capture per student
MINIMUM = 3       # least number of photos needed to save
LIME_BGR = (60, 255, 184)   # OpenCV uses BGR order


def main():
    init_db()
    name = input("Student name: ").strip()
    roll_no = input("Roll number: ").strip()
    if not name or not roll_no:
        print("Name and roll number are required.")
        return

    cam = cv2.VideoCapture(0)
    if not cam.isOpened():
        print("Could not open the webcam. Close other apps using it and try again.")
        return

    encodings = []
    print("Look at the camera. Press SPACE to capture, Q to finish.")
    print("Tip: slightly turn your head and change expression between photos.")

    while len(encodings) < TARGET:
        ok, frame = cam.read()
        if not ok:
            print("Could not read from the webcam.")
            break

        # Work on a half-size frame for speed
        small = cv2.resize(frame, (0, 0), fx=0.5, fy=0.5)
        rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)
        locations = face_recognition.face_locations(rgb)

        view = frame.copy()
        for top, right, bottom, left in locations:
            cv2.rectangle(view, (left * 2, top * 2), (right * 2, bottom * 2), LIME_BGR, 2)

        status = f"{name}: {len(encodings)}/{TARGET} captured"
        if len(locations) != 1:
            status += "  (need exactly 1 face)"
        cv2.putText(view, status, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, LIME_BGR, 2)
        cv2.imshow("Enrol student", view)

        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break
        if key == ord(" ") and len(locations) == 1:
            encoding = face_recognition.face_encodings(rgb, locations)[0]
            encodings.append(encoding)
            print(f"Captured {len(encodings)}/{TARGET}")

    cam.release()
    cv2.destroyAllWindows()

    if len(encodings) < MINIMUM:
        print(f"Only {len(encodings)} photo(s) captured - need at least {MINIMUM}. Nothing saved.")
        return

    if add_student(name, roll_no, encodings):
        print(f"Saved {name} ({roll_no}) with {len(encodings)} face encodings.")
    else:
        print(f"Roll number {roll_no} is already enrolled. Nothing saved.")


if __name__ == "__main__":
    main()

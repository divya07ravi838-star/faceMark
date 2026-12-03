# FaceMark – Face-Recognition Attendance System

Manual attendance is slow and error-prone. FaceMark recognises students' faces through a webcam and marks attendance automatically.

**Domain:** Computer Vision (AI/ML)  
**Tech:** Python, OpenCV, face_recognition (dlib), SQLite, Flask, HTML/CSS/JavaScript  
**Author:** R. Divyadharshini

## Features
- Enrol students from the browser by capturing 3–8 photos
- Live recognition from the webcam, with a name and match % on screen
- One attendance record per student per day (no duplicates)
- Dashboard with present, absent and attendance rate
- Attendance report by date with search, filter and CSV download

## How it works
1. **Enrol:** each photo is converted to a 128-number face encoding and stored in SQLite.
2. **Recognise:** the browser sends camera frames to the Flask server, which compares each face with the stored encodings (match if distance ≤ 0.5).
3. **Mark:** a match is saved to the `attendance` table with date, time and confidence.

## Project structure
```
app.py            Flask backend (API + serves the frontend)
db.py             SQLite helpers
enroll.py         Optional command-line enrolment
recognize.py      Optional command-line recognition
static/index.html Frontend
```

## Setup
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
pip install face_recognition --no-deps
python app.py
```
Then open **http://localhost:5000** (the camera works only on localhost or HTTPS).

On Python 3.14 `dlib-bin` provides a prebuilt dlib. `face_recognition` is installed with `--no-deps` so pip does not try to compile dlib itself.

## Privacy
`attendance.db` holds names and face encodings (biometric data), so it is excluded from Git. Enrol only with people's consent.

## Limitations and future work
- No liveness check yet, so a photo of a student could fool the camera (planned: blink detection)
- Accuracy depends on lighting and camera angle
- Designed for a single class on one machine

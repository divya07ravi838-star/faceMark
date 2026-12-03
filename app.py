"""app.py - Flask backend for FaceMark.

Run:  py app.py        then open  http://localhost:5000
The browser camera sends frames here; this server detects/recognises faces,
stores everything in attendance.db and serves the frontend in /static.
"""
import base64
import csv
import datetime as dt
import io

import cv2
import face_recognition
import numpy as np
from flask import Flask, Response, jsonify, request, send_from_directory

from db import add_student, get_conn, init_db, load_students

TOLERANCE = 0.5      # lower = stricter (0.45 strict, 0.55 loose)
MIN_PHOTOS = 3       # photos needed to enrol a student
MAX_WIDTH = 640      # frames are shrunk to this width for speed

app = Flask(__name__, static_folder="static", static_url_path="/static")
init_db()
_cache = None        # (students, known encodings, owner index per encoding)


def today():
    return dt.date.today().strftime("%Y-%m-%d")


def known_faces():
    """Load all enrolled encodings once and reuse until students change."""
    global _cache
    if _cache is None:
        students = load_students()
        if students:
            known = np.vstack([s[3] for s in students])
            owner = [i for i, s in enumerate(students) for _ in range(len(s[3]))]
        else:
            known, owner = np.empty((0, 128)), []
        _cache = (students, known, owner)
    return _cache


def decode_image(data_url):
    """data URL (from the browser canvas) -> RGB numpy array, or None."""
    try:
        raw = base64.b64decode(data_url.split(",", 1)[-1])
        img = cv2.imdecode(np.frombuffer(raw, np.uint8), cv2.IMREAD_COLOR)
        if img is None:
            return None
        h, w = img.shape[:2]
        if w > MAX_WIDTH:
            img = cv2.resize(img, (MAX_WIDTH, int(h * MAX_WIDTH / w)))
        return cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    except Exception:
        return None


def rows_for_date(date):
    with get_conn() as conn:
        return conn.execute(
            """SELECT s.id, s.name, s.roll_no, a.time, a.confidence
               FROM students s
               LEFT JOIN attendance a ON a.student_id = s.id AND a.date = ?
               ORDER BY s.name""",
            (date,),
        ).fetchall()


def as_dicts(rows):
    return [
        {"id": i, "name": n, "roll_no": r, "present": t is not None,
         "time": t, "confidence": c}
        for i, n, r, t, c in rows
    ]


@app.get("/")
def index():
    return send_from_directory("static", "index.html")


@app.get("/api/students")
def students():
    return jsonify(as_dicts(rows_for_date(today())))


@app.post("/api/students")
def enrol():
    global _cache
    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "").strip()
    roll_no = (data.get("roll_no") or "").strip()
    images = data.get("images") or []
    if not name or not roll_no:
        return jsonify(error="Name and roll number are required."), 400

    encodings = []
    for url in images:
        rgb = decode_image(url)
        if rgb is None:
            continue
        locations = face_recognition.face_locations(rgb)
        if len(locations) == 1:
            encodings.append(face_recognition.face_encodings(rgb, locations)[0])

    if len(encodings) < MIN_PHOTOS:
        return jsonify(error=f"Only {len(encodings)} usable photo(s). Need at least "
                             f"{MIN_PHOTOS} with exactly one clear face."), 400
    if not add_student(name, roll_no, encodings):
        return jsonify(error=f"Roll number {roll_no} is already enrolled."), 409
    _cache = None
    return jsonify(ok=True, saved=len(encodings))


@app.delete("/api/students/<int:student_id>")
def remove(student_id):
    global _cache
    with get_conn() as conn:
        conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
    _cache = None
    return jsonify(ok=True)


@app.post("/api/recognize")
def recognize():
    data = request.get_json(silent=True) or {}
    rgb = decode_image(data.get("image", ""))
    if rgb is None:
        return jsonify(error="Bad image."), 400

    students_, known, owner = known_faces()
    h, w = rgb.shape[:2]
    locations = face_recognition.face_locations(rgb)
    encodings = face_recognition.face_encodings(rgb, locations)
    faces = []

    for (top, right, bottom, left), enc in zip(locations, encodings):
        face = {"known": False, "name": "Unknown", "confidence": 0, "new": False,
                "box": {"top": top / h, "right": right / w,
                        "bottom": bottom / h, "left": left / w}}
        if len(known):
            dist = face_recognition.face_distance(known, enc)
            best = int(np.argmin(dist))
            if dist[best] <= TOLERANCE:
                sid, name, roll_no, _ = students_[owner[best]]
                conf = round((1 - float(dist[best])) * 100, 1)
                now = dt.datetime.now()
                with get_conn() as conn:
                    cur = conn.execute(
                        "INSERT OR IGNORE INTO attendance (student_id, date, time, confidence) "
                        "VALUES (?, ?, ?, ?)",
                        (sid, now.strftime("%Y-%m-%d"), now.strftime("%H:%M:%S"), conf),
                    )
                face.update(known=True, name=name, roll_no=roll_no,
                            confidence=conf, new=cur.rowcount == 1)
        faces.append(face)
    return jsonify(faces=faces)


@app.get("/api/attendance")
def attendance():
    date = request.args.get("date") or today()
    return jsonify(date=date, rows=as_dicts(rows_for_date(date)))


@app.get("/api/stats")
def stats():
    rows = rows_for_date(today())
    total = len(rows)
    present = sum(1 for r in rows if r[3] is not None)
    rate = round(present / total * 100) if total else 0
    return jsonify(total=total, present=present, absent=total - present, rate=rate)


@app.get("/api/export")
def export():
    date = request.args.get("date") or today()
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["Name", "Roll No", "Date", "Status", "Time", "Match %"])
    for _, name, roll, t, c in rows_for_date(date):
        writer.writerow([name, roll, date, "Present" if t else "Absent", t or "", c or ""])
    return Response(buf.getvalue(), mimetype="text/csv",
                    headers={"Content-Disposition": f"attachment; filename=attendance_{date}.csv"})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)

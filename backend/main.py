from fastapi import FastAPI, UploadFile, File, Form, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import face_recognition
import numpy as np
import io
from PIL import Image
import json
import os

from .db import SessionLocal, engine, Base
from .models import Student, FaceEncoding, Attendance

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def image_bytes_to_np(img_bytes: bytes):
    img = Image.open(io.BytesIO(img_bytes)).convert('RGB')
    return np.array(img)

@app.post('/register')
async def register_student(name: str = Form(...), clazz: str = Form(...), file: UploadFile = File(...), db: Session = Depends(get_db)):
    content = await file.read()
    img_np = image_bytes_to_np(content)
    face_locations = face_recognition.face_locations(img_np)
    if len(face_locations) == 0:
        raise HTTPException(status_code=400, detail='No face found in the uploaded image')
    encodings = face_recognition.face_encodings(img_np, known_face_locations=face_locations)
    if len(encodings) == 0:
        raise HTTPException(status_code=400, detail='Could not compute face encoding')
    encoding = encodings[0].tolist()

    student = Student(name=name, clazz=clazz)
    db.add(student)
    db.commit()
    db.refresh(student)

    face_row = FaceEncoding(student_id=student.id, encoding=json.dumps(encoding))
    db.add(face_row)
    db.commit()

    return {"status":"ok", "student_id": student.id}

@app.post('/recognize')
async def recognize(file: UploadFile = File(...), clazz: str = Form(None), db: Session = Depends(get_db)):
    content = await file.read()
    img_np = image_bytes_to_np(content)
    face_locations = face_recognition.face_locations(img_np)
    if len(face_locations) == 0:
        raise HTTPException(status_code=400, detail='No face found')
    encodings = face_recognition.face_encodings(img_np, known_face_locations=face_locations)
    if len(encodings) == 0:
        raise HTTPException(status_code=400, detail='Could not compute encoding')
    unknown = encodings[0]

    all_faces = db.query(FaceEncoding).all()
    known_encodings = []
    known_student_ids = []
    for row in all_faces:
        arr = json.loads(row.encoding)
        known_encodings.append(np.array(arr))
        known_student_ids.append(row.student_id)

    if len(known_encodings) == 0:
        raise HTTPException(status_code=400, detail='No registered faces')

    distances = face_recognition.face_distance(known_encodings, unknown)
    best_idx = int(np.argmin(distances))
    best_distance = float(distances[best_idx])

    THRESHOLD = float(os.getenv('THRESHOLD','0.5'))
    if best_distance > THRESHOLD:
        return {"status":"unknown", "distance": best_distance}

    matched_student_id = known_student_ids[best_idx]
    student = db.query(Student).filter(Student.id == matched_student_id).first()

    attendance = Attendance(student_id=matched_student_id, clazz=clazz or student.clazz)
    db.add(attendance)
    db.commit()

    return {"status":"ok", "student": {"id": student.id, "name": student.name, "class": student.clazz}, "distance": best_distance}

@app.get('/students')
def list_students(db: Session = Depends(get_db)):
    students = db.query(Student).all()
    return [{"id": s.id, "name": s.name, "class": s.clazz} for s in students]

@app.get('/attendance')
def get_attendance(limit: int = 100, db: Session = Depends(get_db)):
    rows = db.query(Attendance).order_by(Attendance.recorded_at.desc()).limit(limit).all()
    return [{"id": r.id, "student_id": r.student_id, "class": r.clazz, "recorded_at": r.recorded_at.isoformat(), "method": r.method} for r in rows]

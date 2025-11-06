Student Attendance App (Mobile + Backend)

This package contains:
- mobile-app/   -> React Native (Expo) app ready to build (APK)
- backend/      -> FastAPI backend for registration, recognition, and attendance storage
- migrations.sql -> MySQL schema to create necessary tables

Quick start (backend):
1. Create a Python virtualenv and install dependencies:
   python -m venv venv
   source venv/bin/activate   # or venv\Scripts\activate on Windows
   pip install -r backend/requirements.txt
2. Create MySQL database and user, then run migrations.sql:
   mysql -u root -p < migrations.sql
3. Set environment variables if needed: DB_USER, DB_PASS, DB_HOST, DB_NAME
4. Run the backend:
   uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000

Notes:
- face_recognition depends on dlib. Installing on Windows can be difficult. Use Ubuntu or Docker if you face build issues.
- For mobile testing on emulator: Android emulator should use 10.0.2.2 to reach host machine. For a real device, replace BACKEND URL in mobile-app/utils/api.js with your machine's LAN IP (e.g., http://192.168.1.4:8000).

APK build (mobile):
1. cd mobile-app
2. npm install
3. npx expo login   # create or use your Expo account
4. npx expo build:android -t apk

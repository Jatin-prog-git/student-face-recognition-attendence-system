FROM python:3.10-slim

# Install system dependencies required for dlib / face_recognition
RUN apt-get update && apt-get install -y \
    build-essential cmake git libgtk2.0-dev pkg-config libavcodec-dev libavformat-dev libswscale-dev \
    libopenblas-dev liblapack-dev libx11-dev libjpeg-dev libboost-all-dev \
    && rm -rf /var/lib/apt/lists/*

# Create app dir
WORKDIR /app

# copy files
COPY . /app

# install pip deps
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

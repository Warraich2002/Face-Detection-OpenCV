import streamlit as st
import cv2
import numpy as np
from PIL import Image

st.title("👁️ Face Detection App (Day 56)")
st.write("Upload an image and detect faces using OpenCV Haar Cascade.")

uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])

if uploaded_file:
    img = Image.open(uploaded_file)
    img_np = np.array(img)
    gray = cv2.cvtColor(img_np, cv2.COLOR_BGR2GRAY)

    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

    for (x, y, w, h) in faces:
        cv2.rectangle(img_np, (x, y), (x+w, y+h), (0, 255, 0), 2)

    st.image(img_np, caption=f"Detected {len(faces)} face(s)", use_container_width=True)

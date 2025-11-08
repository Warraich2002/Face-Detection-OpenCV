# Day 56 – Face Detection with OpenCV 🧠

## 🎯 Objective
Detect faces in images and webcam streams using OpenCV’s pre-trained Haar Cascade classifier.

## 🧩 Features
- Real-time face detection via webcam
- Face detection from static images
- Optional Streamlit app for web interface

## ⚙️ How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run from webcam:
   ```bash
   python face_detection_webcam.py
   ```
3. Run on image:
   ```bash
   python face_detection_pic.py
   ```
4. Run Streamlit app (optional):
   ```bash
   streamlit run app.py
   ```

## 📘 Concepts Learned
- Haar Cascade Classifier  
- Image preprocessing (grayscale conversion)  
- Real-time video capture with OpenCV  
- Integrating Computer Vision with Streamlit

## ✅ Output
Green boxes around detected faces in image or live video feed.

## Author
Muhammad Babar Ayyaz
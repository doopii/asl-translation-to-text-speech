"""
Main application entry point.
Handles webcam feed, YOLO inference, and real-time translation.
"""

from ultralytics import YOLO
import cv2

MODEL_PATH = '../models/best.pt'

# Load YOLO model
model = YOLO(MODEL_PATH)

# Open webcam (0 = default camera)
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

print("Press 'q' to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame.")
        break

    # Run YOLO inference
    results = model.predict(frame, conf=0.25, verbose=False)
    result_img = results[0].plot()

    # Show result
    cv2.imshow('Sign Language Detection', result_img)

    # Exit on 'q' key
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

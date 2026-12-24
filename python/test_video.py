
import cv2
import time
import requests
from collections import deque
from ultralytics import YOLO

# Load YOLO model
model = YOLO("yolo11n.pt")

# Spring Boot API
API_URL = "http://localhost:8080/crowd"
STATION_ID = 2

# Demo camera-zone capacity
# Change this after measuring the actual camera coverage
CAMERA_CAPACITY = 15

# Open Railway video
cap = cv2.VideoCapture("videos/railway.mp4")

if not cap.isOpened():
    print("ERROR: Railway video not found!")
    exit()

# Create two windows
cv2.namedWindow("Original Railway Video", cv2.WINDOW_NORMAL)
cv2.namedWindow("YOLO Crowd Detection", cv2.WINDOW_NORMAL)

# Store last 10 frame counts
count_history = deque(maxlen=10)

last_sent_time = 0

while cap.isOpened():

    # Read video frame
    success, frame = cap.read()

    if not success:
        print("Video finished!")
        break

    # Show original video without modifying the frame
    cv2.imshow("Original Railway Video", frame)

    # YOLO detection
    results = model(
        frame,
        imgsz=960,
        conf=0.20,
        iou=0.50,
        classes=[0],
        max_det=1000,
        verbose=False
    )

    # Count detected persons
    person_count = 0

    for result in results:
        for box in result.boxes:
            class_id = int(box.cls[0])

            if class_id == 0:
                person_count += 1

    # Calculate average count from last 10 frames
    count_history.append(person_count)
    average_count = sum(count_history) / len(count_history)

    # Determine crowd level using average count
    if average_count >= CAMERA_CAPACITY * 0.85:
        crowd_level = "HIGH"

    elif average_count >= CAMERA_CAPACITY * 0.60:
        crowd_level = "MEDIUM"

    else:
        crowd_level = "LOW"

    # Create detection frame
    detection_frame = results[0].plot()

    # Display current count
    cv2.putText(
        detection_frame,
        f"Current People: {person_count}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    # Display average count
    cv2.putText(
        detection_frame,
        f"Average People: {average_count:.1f}",
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 0),
        2
    )

    # Display crowd level
    cv2.putText(
        detection_frame,
        f"Crowd Level: {crowd_level}",
        (20, 120),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 255),
        2
    )

    # Show YOLO detection window
    cv2.imshow("YOLO Crowd Detection", detection_frame)

    # Print information
    print(
        f"Current: {person_count} | "
        f"Average: {average_count:.1f} | "
        f"Crowd: {crowd_level}"
    )

    # Send data every 2 seconds
    current_time = time.time()

    if current_time - last_sent_time >= 2:

        data = {
            "stationId": STATION_ID,
            "crowdCount": round(average_count),
            "crowdLevel": crowd_level
        }

        try:
            response = requests.post(
                API_URL,
                json=data,
                timeout=5
            )

            print("API Response:", response.status_code)

        except requests.exceptions.RequestException as e:
            print("API Error:", e)

        last_sent_time = current_time

    # Press Q to close windows
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()

print("Railway monitoring stopped.")

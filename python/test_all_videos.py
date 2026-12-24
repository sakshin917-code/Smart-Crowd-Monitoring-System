
import cv2
import time
import requests
from collections import deque
from ultralytics import YOLO

# Load YOLO model only once
model = YOLO("yolo11n.pt")

API_URL = "http://localhost:8080/crowd"

# Three video configurations
cameras = {
    "Railway": {
        "path": "videos/railway.mp4",
        "station_id": 2,
        "history": deque(maxlen=10),
        "last_sent": 0
    },

    "Bus": {
        "path": "videos/bus.mp4",
        "station_id": 6,
        "history": deque(maxlen=10),
        "last_sent": 0
    },

    "Metro": {
        "path": "videos/metro.mp4",
        "station_id": 7,
        "history": deque(maxlen=10),
        "last_sent": 0
    }
}

# Open all videos
for name, camera in cameras.items():

    camera["cap"] = cv2.VideoCapture(camera["path"])

    if not camera["cap"].isOpened():
        print(name, "VIDEO NOT FOUND!")
        raise SystemExit

    cv2.namedWindow(name + " - Original", cv2.WINDOW_NORMAL)
    cv2.namedWindow(name + " - YOLO Detection", cv2.WINDOW_NORMAL)

    print(name, "VIDEO STARTED")

print("All three camera feeds started!")

try:

    while True:

        for name, camera in cameras.items():

            cap = camera["cap"]

            # Read video frame
            success, frame = cap.read()

            # Restart video when it finishes
            if not success:
                cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                success, frame = cap.read()

            if not success:
                continue

            # Show original video
            cv2.imshow(name + " - Original", frame)

            # YOLO person detection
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
                    if int(box.cls[0]) == 0:
                        person_count += 1

            # Calculate average of last 10 frames
            camera["history"].append(person_count)

            average_count = (
                sum(camera["history"]) /
                len(camera["history"])
            )

            # Demo crowd thresholds
            if average_count >= 21:
                crowd_level = "HIGH"

            elif average_count >= 11:
                crowd_level = "MEDIUM"

            else:
                crowd_level = "LOW"

            # Create detection frame
            detection_frame = results[0].plot()

            # Display information
            cv2.putText(
                detection_frame,
                f"Location: {name}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 0),
                2
            )

            cv2.putText(
                detection_frame,
                f"Current People: {person_count}",
                (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

            cv2.putText(
                detection_frame,
                f"Average People: {average_count:.1f}",
                (20, 120),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 0),
                2
            )

            cv2.putText(
                detection_frame,
                f"Crowd Level: {crowd_level}",
                (20, 160),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 255),
                2
            )

            cv2.imshow(
                name + " - YOLO Detection",
                detection_frame
            )

            print(
                name,
                "| Current:", person_count,
                "| Average:", round(average_count, 1),
                "| Crowd:", crowd_level
            )

            # Send data to Spring Boot every 2 seconds
            current_time = time.time()

            if current_time - camera["last_sent"] >= 2:

                data = {
                    "stationId": camera["station_id"],
                    "crowdCount": round(average_count),
                    "crowdLevel": crowd_level
                }

                try:
                    response = requests.post(
                        API_URL,
                        json=data,
                        timeout=5
                    )

                    print(
                        name,
                        "API Response:",
                        response.status_code
                    )

                except requests.exceptions.RequestException as e:
                    print(name, "API Error:", e)

                camera["last_sent"] = current_time

        # Press Q to close all windows
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

finally:

    # Release all video resources
    for camera in cameras.values():
        camera["cap"].release()

    cv2.destroyAllWindows()

    print("All crowd monitoring stopped.")

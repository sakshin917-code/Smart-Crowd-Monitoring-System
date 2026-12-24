
from ultralytics import YOLO

# Load YOLO model
model = YOLO("yolo11n.pt")

# Detect people in sample image
results = model("https://ultralytics.com/images/bus.jpg")

# Count people
person_count = 0

for result in results:
    for box in result.boxes:
        class_id = int(box.cls[0])

        if class_id == 0:
            person_count += 1

print("Total People Detected:", person_count)

# Save detected image
results[0].save(filename="detected_people.jpg")

print("Detection Completed Successfully!")

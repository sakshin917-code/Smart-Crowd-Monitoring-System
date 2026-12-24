
import cv2

videos = {
    "Railway": "videos/railway.mp4",
    "Bus": "videos/bus.mp4",
    "Metro": "videos/metro.mp4"
}

for name, path in videos.items():

    cap = cv2.VideoCapture(path)

    if cap.isOpened():
        print(name, "VIDEO OK")
        ret, frame = cap.read()

        if ret:
            print(name, "Frame read successfully")
        else:
            print(name, "Frame reading failed")

    else:
        print(name, "VIDEO NOT FOUND")

    cap.release()

print("Video testing completed.")

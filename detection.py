from pathlib import Path
import os
os.environ["QT_QPA_PLATFORM"] = "xcb"
import cv2
from pathlib import Path
from ultralytics import YOLO


video_path = Path('test video_1.mp4')

cap = cv2.VideoCapture(str(video_path))
if not cap.isOpened():
    print('cannot find the video')

while True:
    ret,frame1 = cap.read()
    if not ret:
        break
    cv2.imshow('video', frame1)
    if cv2.waitKey(1) ==ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

class Vehicle_counter:
    def __init__(self, frame):
        self.model = YOLO('yolo11n.pt')
        self.frame = frame
        self.counter = 0

        self.results =[]

    def process_frame(self, frame):
        result = self.model(frame)
        self.results.append(result)

        boxes = result[0].boxes
        for box in boxes:
            class_id = int(box.cls[0])
            if class_id in [2,3,5,7]:
                # we wil do it tommarrow.






























# import required libraries
from ultralytics import YOLO
import cv2
import os
import torch

# Detection class
class detect:
    def __init__(self):
        # set device if GPU available else cpu
        device="cuda" if torch.cuda.is_available() else "cpu"

        # Get Yolo model path
        path=os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
        model_path=os.path.join(path,"Models","yolov8n.pt")
        self.model=YOLO(model_path).to(device)

        # Target classes to detect
        self.target_classes=["person"]
    
    def show(self,frame):
        # Run detections
        results=self.model(frame,iou=0.5,conf=0.5)
        detection=[]

        # Iterate over detection results
        for result in results:
            for box in result.boxes:
                if box is None:
                    continue           # skip if box is empty

                # Get class id & name
                class_id=int(box.cls[0])
                class_name=self.model.names[class_id]

                # skip unwanted classes
                if class_name not in self.target_classes:
                    continue

                # Get bounding boxes coordinates
                x1,y1,x2,y2=map(int,box.xyxy[0])

                # Get confidence score
                confidence=round(float(box.conf[0]),2)

                # Append detection info
                detection.append(([x1,y1,(x2-x1),(y2-y1)],confidence,class_name))

        return frame,detection,results

        
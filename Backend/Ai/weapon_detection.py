# import required libraries
from ultralytics import YOLO
import os
import cv2
import torch

# weapon detection class
class WeaponDetection:
    def __init__(self):
        # select device if GPU is available else CPU
        device="cuda" if torch.cuda.is_available() else "cpu"

        # path to weapon detection model
        path=os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
        model_path=os.path.join(path,"Models","weapon.pt")

        # load model for weapon detection
        self.model=YOLO(model_path).to(device)


    def detect(self,frame):
        # run the weapon detection
        results=self.model(frame,conf=0.5)
        weapons=[]

        # iterate over detected boxes
        for result in results:
            for box in result.boxes:
                # skip if box is empty
                if box is None:
                    continue

                # extract confidence and coordinates of box
                confidence=round(float(box.conf[0]),2)
                x1,y1,x2,y2=map(int,box.xyxy[0])

                # get class name
                class_id=int(box.cls[0])
                class_name=self.model.names[class_id]

                # draw rectangle and text on object
                cv2.rectangle(frame,(x1,y1),(x2,y2),(0,0,255),2)
                cv2.putText(frame,f"{class_name} {confidence}",(x1,y1-10),cv2.FONT_HERSHEY_SIMPLEX,0.7,(0,0,255),2)

                # save weapon information
                weapons.append({
                    "box":[x1,y1,x2,y2]
                })

        return frame,weapons
    
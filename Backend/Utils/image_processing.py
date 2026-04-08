# import libraries
import cv2
import numpy as np

# image_process class for image enhancement in low light 
class image_process:
    def __init__(self):

        # initilize clahe
        self.clahe=cv2.createCLAHE(
            clipLimit=2.0,
            tileGridSize=(8,8)
        )

    # apply gamma correction to adjust brightness
    def apply_gamma(self,frame,gamma=1.5):
        inverse_gamma=1.0/gamma

        # Create lookup table for all pixel values
        table=np.array([((i/255.0)**inverse_gamma)*255 for i in np.arange(0,256)]).astype("uint8")

        # apply lookup table
        return cv2.LUT(frame,table)
    
    # apply clahe to to enhance contrast
    def apply_clahe(self,frame):
        # convert to LAB color space
        lab=cv2.cvtColor(frame,cv2.COLOR_BGR2LAB)

        # split channels
        l,a,b=cv2.split(lab)

        # apply clahe on l channel
        l=self.clahe.apply(l)

        # merge channels back
        lab=cv2.merge((l,a,b))

        # convert back to BGR
        return cv2.cvtColor(lab,cv2.COLOR_Lab2BGR)
    
    # Apply full enhancement pipeline: gamma + CLAHE
    def apply(self,frame):
        frame=self.apply_gamma(frame)
        frame=self.apply_clahe(frame)
        return frame
        
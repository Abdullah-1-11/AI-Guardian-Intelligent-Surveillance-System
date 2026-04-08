# import required libraries
import cv2
import time

# camera stream class
class cameraStream:
    def __init__(self,source):
        self.source=source 
        self.cap=cv2.VideoCapture(self.source)

        # raise error if video source is not accessible
        if not self.cap.isOpened():
            raise Exception("Video Not Opened")
        
        # set time for fps calculation
        self.prev_time=0
        self.curr_time=0
        
    def get_frame(self):
        while True:
            ret,frame=self.cap.read()
            if not ret:
                break

            # calculate fps
            self.curr_time=time.time()
            self.fps=1/(self.curr_time-self.prev_time) if self.prev_time !=0 else 0
            self.prev_time=self.curr_time

            # overlay fps on frame
            cv2.putText(frame,f"fps{int(self.fps)}",(20,50),cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),2)

            return frame
            
    def release_stream(self):
        # release video capture object
        self.cap.release()
                
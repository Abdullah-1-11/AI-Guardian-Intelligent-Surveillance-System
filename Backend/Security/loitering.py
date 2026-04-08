# import libraries
import time
import threading

# import own created email module for alerts
from Alerts.email_alert import EmailAlert
# initilize email alert system
alert=EmailAlert()

# Loitering class
class LoiteringCheck:
    def __init__(self,threshold_time=30):       # threshold_time=30 
        self.threshold_time=threshold_time

        # track person id and their first detection time
        self.history={}

    def loitering_check(self,frame,tracked):
        # current time 
        self.current_time=time.time()

        # Iterate over all confirmed tracks
        for track in tracked:
            # skip unconfirmed track
            if not track.is_confirmed():
                continue

            # get track id and bounding boxes
            track_id=track.track_id
            l,t,r,b=map(int,track.to_ltrb())

            # record first seen time
            if track_id not in self.history:
                self.history[track_id]=self.current_time
            
            # calculate time spent in area
            time_spent=self.current_time-self.history[track_id]

            # trigger alert if loitering threshold time exceeded
            if time_spent>self.threshold_time:
                threading.Thread(target=alert.send,args=(frame,"Lotering",track_id,)).start()
                
        return frame

# import libraries
import threading

# import own created email module for alerts
from Alerts.email_alert import EmailAlert
# initilize email alert system
alert = EmailAlert()

# weapon alert class
class WeaponAlert:
    # check if weapon overlaps with tracked person
    def is_overlap(self,weapon,person,faces):
        wx1,wy1,wx2,wy2 = weapon
        px1,py1,px2,py2 = person
        for face in faces:
            fx1,fy1,fx2,fy2=face["box"]
            face_center_x=(fx1+fx2)//2
            face_center_y=(fy1+fy2)//2

            # check if face is inside person box
            if (px1<face_center_x<px2 and py1<face_center_y<py2):

                # check if weapon center inside person box
                center_x=(wx1+wx2)//2
                center_y=(wy1+wy2)//2
                return (px1<center_x<px2 and py1<center_y<py2)

    # process weapons and tracks to send alerts
    def process(self,frame,weapons,tracks,faces):

        # Iterate over all confirmed tracks
        for track in tracks:
            # skip unconfirmed track
            if not track.is_confirmed():
                continue

            # get track id and bounding boxes
            track_id = track.track_id
            l,t,r,b = map(int,track.to_ltrb())
            person_box = [l,t,r,b]

            # check each weapon for overlap
            for weapon in weapons:
                weapon_box = weapon["box"]

                if self.is_overlap(weapon_box,person_box,faces):
                    # trigger email alert in new thread
                    threading.Thread(
                        target=alert.send,
                        args=(frame,"Weapon_Detected",track_id)
                    ).start()
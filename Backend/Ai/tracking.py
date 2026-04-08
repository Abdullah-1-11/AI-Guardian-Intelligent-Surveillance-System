# import required libraries
import cv2
from deep_sort_realtime.deepsort_tracker import DeepSort

# object tracking class
class object_id:
    def __init__(self):
        # initilize deepsort custom parameters
        self.tracker = DeepSort(max_age=30,n_init=3,max_iou_distance=0.7)
    
    def assign(self,frame,detection):
        # update tracker with current detections
        tracks=self.tracker.update_tracks(detection,frame=frame)

        # Iterate over all confirmed tracks
        for track in tracks:
            # skip unconfirmed track
            if not track.is_confirmed():
                continue

            # get track id and bounding boxes
            track_id=track.track_id
            l,t,r,b=map(int,track.to_ltrb())

            # draw rectangle around object
            cv2.rectangle(frame,(l,t),(r,b),(0,0,255),1)

            # get class name and confidence of object
            class_name=track.det_class
            confidence=round(float(track.det_conf),2) if track.det_conf else 0

            # put text (track id, class name, confidence) above box
            cv2.putText(frame,f"{track_id} {class_name} {confidence}",(l,t-10),cv2.FONT_HERSHEY_SIMPLEX,0.7,(0,0,255),2)

        return frame,tracks

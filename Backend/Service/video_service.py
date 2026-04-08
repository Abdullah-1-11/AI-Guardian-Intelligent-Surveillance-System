# import own created modules
from Camera.camera_stream import cameraStream
from Utils.image_processing import image_process
from Ai.detection import detect
from Ai.tracking import object_id
from Ai.face_recognition_module import Facerecogination
from Security.loitering import LoiteringCheck
from Ai.weapon_detection import WeaponDetection
from Security.weapons import WeaponAlert
from Service.video_recording import record

# import libraries
import cv2
import time

"""
   video_source=0 (For Laptop camera)
   video_source=1/2 (For External cameras)
   video_source=complete_video_path (For video)
   video_source=rtsp://username:password@ip_address:port/stream (For RTSP Camera (IP Camera))

"""

# initilize vidoe source now we use (laptop camera)
video_source=0

# Create objects of own created module classes
cap=cameraStream(video_source)
process=image_process()
detector=detect()
id=object_id()
recognized=Facerecogination()
loter=LoiteringCheck()
weapon=WeaponDetection()
weapon_alert=WeaponAlert()

# global variables
total_frame=0
detection=[]
track=[]
result=[]

# Camera controller 
camera_on=True

def generate_frames():
    # use global variables 
    global total_frame,detection,track,result,camera_on

    while True:
        # camera On & Off Controller
        if not camera_on:
            time.sleep(0.002)
            continue

        # Get frame from camera_stream file
        frame=cap.get_frame()

        # resize frame for fps improvement
        frame = cv2.resize(frame, (640, 360))

        # used for improve fps
        total_frame +=1
        
        # apply gama & clahe on frame for night detection
        frame=process.apply(frame)
        
        # detect objects through yolo on after every 10 frames
        if total_frame %10==0:
            frame,detection,result=detector.show(frame)
        
        # use Deepsort for object tracking
        if detection:
           frame,track=id.assign(frame,detection)

        # run face_recogination on after every 12 frame
        if total_frame %12==0:
            frame,face=recognized.recoginize(frame)

        # Detect weapons on after every 12 frame
        if total_frame %12==0:
            frame,weapons=weapon.detect(frame)
        else:
            weapons=[]

        # pass frames for video recording
        record.buffer_frames(frame)
        record.update(frame)

        # run weapon alert module
        if track and weapons:
            weapon_alert.process(frame,weapons,track,face)

        # Check loitering person for 20 seconds
        if track:
            loter.loitering_check(frame,track)

        # if frame in empty then end loop
        if frame is None:
            break

        # frame encoding 
        _,bufffer=cv2.imencode(".jpg",frame)

        # used for contineous streaming
        yield(
            b"--frame\r\n"
            b"Content-Type:image/jpeg\r\n\r\n"
            +bufffer.tobytes()
            +b"\r\n"
        )

# camera stream stop through dashbord stop button
def stop():
    global camera_on
    camera_on=False

# camera stream start through dashbord start button
def start():
    global camera_on
    camera_on=True
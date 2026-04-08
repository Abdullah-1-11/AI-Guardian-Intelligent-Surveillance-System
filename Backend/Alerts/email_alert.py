# import required libraries
import time
import smtplib
from email.message import EmailMessage
import cv2
import os

# import custom modules for event managment and video recording
from Event_Manager.event_manager import eventsmanager
from Service.video_recording import record

# email alert class
class EmailAlert:
    def __init__(self):

        self.sender_email="your_email@gmail.com"             # sender email address
        self.password="your_16_digit_app_password"           # sender 16 digits app password
        self.reciever_email="receiver_email@gmail.com"       # reciever email address

        # sets to avoid duplicate alerts
        self.event_set=set()
        self.video_event_set=set()

    def send(self,frame,event,track_id):
        # combine event & track_id to avoid duplicates
        event_data=f"{event}_{track_id}"
        if event_data in self.event_set:
            return
        self.event_set.add(event_data)

        # create email message
        msg=EmailMessage()
        msg["Subject"]=f"⚠️ {event} Alert"
        msg["From"]=self.sender_email
        msg["To"]=self.reciever_email
        msg.set_content(
            f"""Security Alert Detected \n
            Event: {event} \n
            ID: {track_id} \n
            {time.ctime()}"""
        )

        # save captured image
        time_stamp=int(time.time())
        img_path=f"{event}_{track_id}_{time_stamp}.jpg"
        path=os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
        file_path=os.path.join(path,"Events","Images",img_path)
        cv2.imwrite(file_path,frame)
  
        # record event video
        video_file=f"{event}_{track_id}_{time_stamp}.mp4"    
        if video_file in self.video_event_set:
            return    
        self.video_event_set.add(video_file)
        video_file_path=os.path.join(path,"Events","Videos",video_file)
        record.start_recording(video_file_path,track_id,event)

        # store event in eventmanager for dashbord/history
        eventsmanager.add_event(event,track_id,img_path,video_file)

        # attach image to email
        with open(file_path,"rb") as f:
            img_data=f.read()
            msg.add_attachment(
                img_data,
                maintype="image",
                subtype="jpg",
                filename="Evidence.jpg"
            )

        # attach video to email
        with open(video_file_path,"rb") as f:
            video_data=f.read()
            msg.add_attachment(
                video_data,
                maintype="video",
                subtype="mp4",
                filename="Evidence.mp4"
            )
        
        # send email via Gmail smtp
        with smtplib.SMTP_SSL("smtp.gmail.com",465) as smtp:
            smtp.login(self.sender_email,self.password)
            smtp.send_message(msg)
        
        # show email sending message in terminal
        print("Email Sent")
        
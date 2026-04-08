# import libraries
import cv2
from collections import deque

# recording class
class Recording:
    # initilize recording buffer and settings
    def __init__(self):
        self.buffer=deque(maxlen=120)                  # store last 120 frames (4 seconds)
        self.active_recordings={}                      # ongoing recordings
        self.fourcc=cv2.VideoWriter_fourcc(*"avc1")    # video codec
        
    # add frame to buffer
    def buffer_frames(self,frame):
        self.buffer.append(frame)

    # start recording for an event
    def start_recording(self,file,track_id,event):
        writer=cv2.VideoWriter(
            file,
            self.fourcc,
            30,
            (640, 360)
        )

        # write buffered frames first
        buffer_copy = list(self.buffer)
        for bf in buffer_copy:
            writer.write(bf)

        # save active recordings info
        self.active_recordings[track_id]={
            "writer":writer,
            "frames_left":120,                    # store 120 frames after event (4 seconds)
            "event":event,
            "video_path":file
        }

    # update active recordings with new frames
    def update(self,frame):
        for event in list(self.active_recordings.keys()):
            rec=self.active_recordings[event]
            rec["writer"].write(frame)
            rec["frames_left"]-=1

            # stop recording after 120 frames
            if rec["frames_left"]<=0:
                rec["writer"].release()

                # update video path in event manager
                from Event_Manager.event_manager import eventsmanager
                eventsmanager.update_video(
                    rec["event"],
                    event,
                    rec["video_path"]
                )

                # del active recordings
                del self.active_recordings[event]

# Singleton instance for use in project
record=Recording()
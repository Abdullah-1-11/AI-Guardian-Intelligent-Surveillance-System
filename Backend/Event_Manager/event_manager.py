# import required libraries
import time
import os

# global list to store all events
events=[]

# event manager class
class EventManager:
    """
        Add a new event to the event list.

        Args:
            event (str): Event type (e.g., "Loitering", "Weapon")
            track_id (int): Unique ID of the tracked person
            photo_file (str): Path to captured image
            video_file (str): Path to recorded video (optional)
        """ 
    def add_event(self,event,track_id,photo_file,video_file):
        events.append({
            "event":event,
            "track_id":track_id,
            "image":f"/images/{os.path.basename(photo_file)}",
            "video":None,       # video will be updated later after recording
            "time":time.ctime()
        })


    def update_video(self, event, track_id, video_file):
        """
        Update the corresponding event with recorded video path.

        Args:
            event (str): Event type
            track_id (int): Person ID
            video_file (str): Path to recorded video
        """
        for e in events:
            if e["event"] == event and e["track_id"] == track_id and e["video"] is None:
                e["video"] = f"/videos/{os.path.basename(video_file)}"
                break
            

    def get_event(self):
        # retrive all recorded events
        return events
    
    
# singleton instance to be used across the project
eventsmanager=EventManager()
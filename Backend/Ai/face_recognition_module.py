# import required libraries
import face_recognition 
import cv2
import os

# Face recogination class
class Facerecogination:
    def __init__(self):
        # set face recogination images path
        path=os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
        faces_path=os.path.join(path,"Face_recogination_images")

        # lists to store known persons face encodings and names
        self.known_encodings=[]
        self.known_name=[]

        # load all images and encode faces
        for file in os.listdir(faces_path):
            image_path=os.path.join(faces_path,file)
            image=face_recognition.load_image_file(image_path)
            encodings=face_recognition.face_encodings(image)

            # add only if face encoding exsist
            if len(encodings)>0:
                self.known_encodings.append(encodings[0])
                name=os.path.splitext(file)[0]
                self.known_name.append(name)
    

    def recoginize(self,frame):
        history=[]

        # convert BGR to RGB
        rgb=cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)

        # detect face location and encoding
        face_locations=face_recognition.face_locations(rgb)
        face_encodings=face_recognition.face_encodings(rgb,face_locations)

        # iterate over all faces         
        for (top,right,bottom,left),face_encoding in zip(face_locations,face_encodings):
            # compare with known faces
            matches=face_recognition.compare_faces(self.known_encodings,face_encoding)

            # Default to unknown
            name="Unknown"

            if True in matches:
                # if matched get the first matched index
                index=matches.index(True)
                name=self.known_name[index]
            
            # draw rectange and name of face
            cv2.rectangle(frame,(left,top),(right,bottom),(0,0,255),2)
            cv2.putText(frame,f"{name}",(left,top-10),cv2.FONT_HERSHEY_SIMPLEX,0.7,(0,0,255),2)

            # record unknown faces for alerts
            if name=="Unknown":
                history.append(
                    {
                        "box":[left,top,right,bottom],
                    }
                )
                
        return frame,history
    
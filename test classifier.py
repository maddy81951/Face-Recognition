# DETECT THE FACE AND NAME IT IF IT IS ALREADY IN OUR DATABASE
import cv2
import numpy as np
import os
from PIL import Image
def draw_boundary(img,classifier,scaleFactor,minNeighbour,col,text,clf):
    gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    features = classifier.detectMultiScale(gray,scaleFactor,minNeighbour)
    coords = []
    for (x,y,w,h) in features:
        cv2.rectangle(img,(x,y),(x+w,y+h),col,2)
        id,pred = clf.predict(gray[y:y+h,x:x+w])
        accuracy = int(100*(1-pred/300))
        if (accuracy>75):
            if (id==1):
                cv2.putText(img,"Madhurima",(x,y-5),cv2.FONT_HERSHEY_SIMPLEX,0.8,col,1,cv2.LINE_AA)
            if (id==2):
                cv2.putText(img,"Jayanta",(x,y-5),cv2.FONT_HERSHEY_SIMPLEX,0.8,col,1,cv2.LINE_AA)
            if (id==3):
                cv2.putText(img,"Suparna",(x,y-5),cv2.FONT_HERSHEY_SIMPLEX,0.8,col,1,cv2.LINE_AA)
        else:
            cv2.putText(img,"Unrecognized",(x,y-5),cv2.FONT_HERSHEY_SIMPLEX,0.8,(0,0,255),1,cv2.LINE_AA)
        coords = [x,y,w,h]
    return coords

def recognize(img,clf,faceCascade):
    coords = draw_boundary(img,faceCascade,1.1,10,(255,255,255),"Face",clf)
    return img
faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
clf = cv2.face.LBPHFaceRecognizer_create()
clf.read("Classifier.xml")
vdo_capture = cv2.VideoCapture(0)
while True:
    ret,img = vdo_capture.read()
    img = recognize(img,clf,faceCascade)
    cv2.imshow("Face Detection",img)
    if cv2.waitKey(1)==13:
        break
vdo_capture.release()
cv2.destroyAllWindows()

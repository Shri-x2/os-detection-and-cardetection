import cv2
import sys, numpy as np, os

datasets = "Shriyans"
path = "C:/Users/shryv/Documents/Shriyans JetLearn/opencv"
subdata = "cars"
path = os.path.join(datasets, subdata)
if not os.path.isdir(path):
    os.mkdir(path)
w, h = 200, 200

carcascade = cv2.CascadeClassifier("carcascade.xml") #I dont know the car cascade classifier so I am using the face cascade classifier for now. 
cam = cv2.VideoCapture(0)
count = 0
while cam.isOpened():
    ret, frame = cam.read()
    if ret == True:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = carcascade.detectMultiScale(gray, 1.3, 5)
        for (x, y, w, h) in faces:
            count += 1
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            #car = gray[y:y+h, x:x+w]
            #face_resize = cv2.resize(car, (w, h))
            #cv2.imwrite("%s/%s.png" % (path, count), face_resize)
        cv2.imshow("Face", frame)
        key = cv2.waitKey(0)
        if key == 27 or count >= 100:
            break
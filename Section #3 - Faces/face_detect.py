import cv2 as cv
import numpy as np

img = cv.imread('../Resources/Photos/group 2.jpg')
cv.imshow('Lady', img)

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
haar_cascade = cv.CascadeClassifier('haar_face.xml')
faces_rect = haar_cascade.detectMultiScale(gray, scaleFactor=1.2, minNeighbors=1)
print(f'There are {len(faces_rect)} faces were detected!')

for (x, y, w, h)  in faces_rect:
    cv.rectangle(img, (x,y), (x+w, y+h), (0,255,0), thickness=1)
        
cv.imshow('Face detect', img)
cv.waitKey(0)
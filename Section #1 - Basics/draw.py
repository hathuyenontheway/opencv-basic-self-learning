import cv2 as cv
import numpy as np

blank = np.zeros((500,500, 3), dtype='uint8')
blank[0:100,0:100] = 0, 0, 0

cv.imshow('Blank', blank)

cv.rectangle(blank, (0,0), (blank.shape[1] // 2, blank.shape[0] // 2), (0,255,0), thickness=-1)
cv.imshow('Rectangle', blank)

cv.circle(blank, (blank.shape[1] // 2, blank.shape[0] // 2), 40, (255,0,0), thickness=-1)
cv.imshow('Circle', blank)

cv.line(blank, (0,0), (blank.shape[1] // 2, blank.shape[0] // 2), (255,255,255), thickness=3)
cv.imshow('Line', blank)

cv.putText(blank, "Hello, I'm Ha Thuyen", (200, 400), cv.FONT_HERSHEY_COMPLEX_SMALL, 1.0, (0,100,0), thickness=2)
cv.imshow('Hello', blank)

cv.waitKey(0)

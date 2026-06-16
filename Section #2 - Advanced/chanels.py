import cv2 as cv
import matplotlib.pyplot as plt
import numpy as np

img = cv.imread('../Resources/Photos/park.jpg')
cv.imshow("Boston", img)

b, g, r = cv.split(img)

cv.imshow("Blue", b)
cv.imshow("Green", g)
cv.imshow("Red", r)

merged = cv.merge([b,g,r])
cv.imshow("Merged Images", merged)

blank = np.zeros(img.shape[:2], dtype='uint8')
cv.imshow("Blank", blank)

blue = cv.merge([b, blank, blank])
green = cv.merge([blank, g, blank])
red = cv.merge([blank, blank, r])

cv.imshow("Merged Blue", blue)
cv.imshow("Merge Green", green)
cv.imshow("Merge Red", red)

cv.waitKey(0)
import cv2 as cv
import matplotlib.pyplot as plt
import numpy as np

img = cv.imread('../Resources/Photos/park.jpg')
cv.imshow("Boston", img)
# plt.imshow(img)
# plt.show()

# BGR to Grayscale
# gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
# cv.imshow("Gray", gray)

#HSV
hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)
cv.imshow("HSV", hsv)

#LAB
# lab = cv.cvtColor(img, cv.COLOR_BGR2LAB)
# cv.imshow("LAB", lab)

#BGR to RGB

# rgb = cv.cvtColor(img, cv.COLOR_BGR2RGB)
# cv.imshow("BGR to RGB", rgb)
# plt.imshow(rgb)
# plt.show()

# HSV to BGR

bgr = cv.cvtColor(hsv, cv.COLOR_HSV2BGR)
cv.imshow("HSV to BGR", bgr)
cv.waitKey(0)
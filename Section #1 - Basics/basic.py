import cv2 as cv

img = cv.imread('../Resources/Photos/park.jpg')
cv.imshow('Boston', img)

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('Gray', gray)

blur = cv.GaussianBlur(img, (7,7), cv.BORDER_DEFAULT)
cv.imshow('Blur', blur)

canny = cv.Canny(blur, 125, 175)
cv.imshow('Canny', canny)

dilated = cv.dilate(canny, (7,7), iterations=3)
cv.imshow('Dilated', dilated)

eroded = cv.erode(canny, (7,7), iterations=3)
cv.imshow('Eroded', eroded)

cropped = img[50:200, 200:400]
cv.imshow('Cropped', cropped)
cv.waitKey(0)
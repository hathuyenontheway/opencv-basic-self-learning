import cv2 as cv

img = cv.imread('../Resources/Photos/cats 2.jpg')
cv.imshow('Cats', img)

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('Gray Cats', gray)

_, simple_threshold = cv.threshold(gray, 127, 255, cv.THRESH_BINARY)
cv.imshow('Simple Threshold', simple_threshold)

result = cv.adaptiveThreshold(gray, 255, cv.ADAPTIVE_THRESH_GAUSSIAN_C, cv.THRESH_BINARY, blockSize=11, C=2)
cv.imshow('Adaptive Threshold', result)

_, inverse_simple_threshold = cv.threshold(gray, 127, 255, cv.THRESH_BINARY_INV)
cv.imshow('Inverse', inverse_simple_threshold)

cv.waitKey(0)
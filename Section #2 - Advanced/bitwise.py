import cv2 as cv
import numpy as np

#Resources
blank = np.zeros((400,400), dtype='uint8')
rectangle = cv.rectangle(blank.copy(), (40,40), (360,360), 255, -1)
circle = cv.circle(blank.copy(), (200,200), 200, 255, -1)

cv.imshow('Rectangle', rectangle)
cv.imshow('Circle', circle)

# Bitwise AND
bitwise_and = cv.bitwise_and(rectangle, circle)
cv.imshow('AND', bitwise_and)

# Bitwise OR
bitwise_or = cv.bitwise_or(rectangle, circle)
cv.imshow('OR', bitwise_or)

# Bitwise XOR
bitwise_xor = cv.bitwise_xor(rectangle, circle)
cv.imshow('XOR', bitwise_xor)

# Bitwise NOT
bitwise_not = cv.bitwise_not(rectangle)
cv.imshow('NOT', bitwise_not)

cv.waitKey(0)
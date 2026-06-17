import cv2 as cv
import matplotlib.pyplot as plt

img = cv.imread('../Resources/Photos/cats 2.jpg')
cv.imshow('Cat', img)

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('Gray', gray)

hist = cv.calcHist([gray], [0], None, [256], [0,256])

plt.plot(hist)
plt.xlabel("Pixel intensity (0–255)")
plt.ylabel("Number of pixels")
plt.title("Grayscale Histogram")
plt.show()

colors = ('b', 'g', 'r')
for i, color in enumerate(colors):
    hist = cv.calcHist([img], [i], None, [256], [0, 256])
    plt.plot(hist, color=color)

plt.title("Color Histogram")
plt.xlabel("Pixel intensity")
plt.ylabel("Count")
plt.show()
    

cv.waitKey(0)
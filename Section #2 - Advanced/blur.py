import cv2 as cv

# Our cats
img = cv.imread('../Resources/Photos/cats.jpg')
cv.imshow("Cats", img)

# Average Blur
average = cv.blur(img, (7,7))
cv.imshow("Average Blur", average)

# Gaussian Blur
gaussian = cv.GaussianBlur(img, (7,7), 0)
cv.imshow("Gaussian Blur", gaussian)

# Median Blur
median = cv.medianBlur(img, 7)
cv.imshow("Median Blur", median)

# Bilateral
bilateral = cv.bilateralFilter(img, 5, 15, 35)
cv.imshow("Bilateral", bilateral)

cv.waitKey(0)
# OpenCV Beginner Exercises

A hands-on exercise set for learning OpenCV from scratch.
Covers image I/O, color spaces, filtering, edge detection, contours, and more.

**Requirements**
```bash
pip install opencv-python numpy matplotlib
```

---

## How to use this guide

Work through exercises in order — each section builds on the previous one.
Every exercise includes an objective, the key functions to use, and a starter template.

---

## Section 1 — Image Basics

### Exercise 01 — Load and display an image
**Objective:** Read an image from disk and show it in a window. Close on any key press.

Key functions: `cv2.imread()`, `cv2.imshow()`, `cv2.waitKey()`, `cv2.destroyAllWindows()`

```python
import cv2

img = cv2.imread("image.jpg")
cv2.imshow("My Image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
```

---

### Exercise 02 — Convert to grayscale
**Objective:** Load a color image and convert it to grayscale. Display both versions.

Key functions: `cv2.cvtColor()`, `cv2.COLOR_BGR2GRAY`

```python
import cv2

img = cv2.imread("image.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imshow("Color", img)
cv2.imshow("Grayscale", gray)
cv2.waitKey(0)
```

---

### Exercise 03 — Resize an image
**Objective:** Resize to a fixed 300×300 size, then resize to 50% of the original.

Key functions: `cv2.resize()`, `fx`, `fy` parameters

```python
import cv2

img = cv2.imread("image.jpg")
fixed = cv2.resize(img, (300, 300))
half  = cv2.resize(img, None, fx=0.5, fy=0.5)
cv2.imshow("Fixed", fixed)
cv2.imshow("Half size", half)
cv2.waitKey(0)
```

---

### Exercise 04 — Crop a region of interest (ROI)
**Objective:** Crop a rectangular area from an image using numpy slicing.

Key concept: `img[y1:y2, x1:x2]`

```python
import cv2

img = cv2.imread("image.jpg")
roi = img[100:300, 150:400]   # [rows, columns]
cv2.imshow("Cropped ROI", roi)
cv2.waitKey(0)
```

> **Challenge:** Let the user draw a rectangle with the mouse and crop that region.

---

### Exercise 05 — Flip and rotate
**Objective:** Flip an image horizontally, vertically, and both. Then rotate it 90°.

Key functions: `cv2.flip()`, `cv2.rotate()`

```python
import cv2

img = cv2.imread("image.jpg")
h_flip  = cv2.flip(img, 1)   # horizontal
v_flip  = cv2.flip(img, 0)   # vertical
rotated = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
```

---

### Exercise 06 — Save a processed image
**Objective:** Load an image, convert to grayscale, and save the result.

Key functions: `cv2.imwrite()`

```python
import cv2

img  = cv2.imread("image.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imwrite("output_gray.jpg", gray)
print("Saved!")
```

---

## Section 2 — Drawing

### Exercise 07 — Draw basic shapes
**Objective:** Create a blank black canvas and draw a rectangle, circle, and line.

Key functions: `cv2.rectangle()`, `cv2.circle()`, `cv2.line()`

```python
import cv2
import numpy as np

canvas = np.zeros((400, 600, 3), dtype=np.uint8)
cv2.rectangle(canvas, (50, 50),  (200, 200), (0, 255, 0), 2)
cv2.circle(canvas,   (350, 150), 80,         (0, 0, 255), -1)
cv2.line(canvas,     (0, 300),   (600, 300), (255, 0, 0), 2)
cv2.imshow("Shapes", canvas)
cv2.waitKey(0)
```

---

### Exercise 08 — Put text on an image
**Objective:** Write your name on an image using different fonts and colors.

Key functions: `cv2.putText()`, `cv2.FONT_HERSHEY_SIMPLEX`

```python
import cv2

img = cv2.imread("image.jpg")
cv2.putText(img, "Hello OpenCV",
            org=(50, 100),
            fontFace=cv2.FONT_HERSHEY_SIMPLEX,
            fontScale=1.5,
            color=(0, 255, 255),
            thickness=2)
cv2.imshow("Text", img)
cv2.waitKey(0)
```

> **Challenge:** Add a semi-transparent background rectangle behind the text.

---

### Exercise 09 — Draw a polygon
**Objective:** Draw a triangle and a pentagon using polylines.

Key functions: `cv2.polylines()`, `cv2.fillPoly()`

```python
import cv2
import numpy as np

canvas = np.zeros((400, 400, 3), dtype=np.uint8)
triangle = np.array([[200, 50], [50, 350], [350, 350]], np.int32)
cv2.polylines(canvas, [triangle], isClosed=True, color=(255, 200, 0), thickness=2)
cv2.imshow("Polygon", canvas)
cv2.waitKey(0)
```

---

## Section 3 — Filtering & Blurring

### Exercise 10 — Compare blur methods
**Objective:** Apply average blur, Gaussian blur, and median blur. Display all 4 images (original + 3 results).

Key functions: `cv2.blur()`, `cv2.GaussianBlur()`, `cv2.medianBlur()`

```python
import cv2
import numpy as np

img    = cv2.imread("image.jpg")
avg    = cv2.blur(img, (7, 7))
gauss  = cv2.GaussianBlur(img, (7, 7), 0)
median = cv2.medianBlur(img, 7)

row = np.hstack([img, avg, gauss, median])
cv2.imshow("Original | Average | Gaussian | Median", row)
cv2.waitKey(0)
```

---

### Exercise 11 — Bilateral filter
**Objective:** Apply bilateral filter and compare to Gaussian blur. Notice that bilateral preserves edges.

Key functions: `cv2.bilateralFilter()`

```python
import cv2
import numpy as np

img      = cv2.imread("image.jpg")
gauss    = cv2.GaussianBlur(img, (9, 9), 0)
bilateral = cv2.bilateralFilter(img, d=9, sigmaColor=75, sigmaSpace=75)

row = np.hstack([img, gauss, bilateral])
cv2.imshow("Original | Gaussian | Bilateral", row)
cv2.waitKey(0)
```

> **Challenge:** Try sigmaColor values of 10, 75, and 150. Observe the difference.

---

### Exercise 12 — Custom kernel with filter2D
**Objective:** Create a sharpening kernel and apply it manually using `filter2D`.

Key functions: `cv2.filter2D()`

```python
import cv2
import numpy as np

img = cv2.imread("image.jpg")

sharpen_kernel = np.array([
    [ 0, -1,  0],
    [-1,  5, -1],
    [ 0, -1,  0]
], dtype=np.float32)

sharpened = cv2.filter2D(img, -1, sharpen_kernel)
cv2.imshow("Sharpened", sharpened)
cv2.waitKey(0)
```

---

## Section 4 — Edge Detection

### Exercise 13 — Sobel edge detection
**Objective:** Compute horizontal and vertical gradients using Sobel. Combine them into one result.

Key functions: `cv2.Sobel()`

```python
import cv2
import numpy as np

img  = cv2.imread("image.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

sobelX = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
sobelY = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
combined = cv2.magnitude(sobelX, sobelY)
combined = np.uint8(np.clip(combined, 0, 255))

cv2.imshow("Sobel edges", combined)
cv2.waitKey(0)
```

---

### Exercise 14 — Canny edge detection
**Objective:** Apply Canny edge detection. Experiment with different threshold values.

Key functions: `cv2.Canny()`

```python
import cv2

img     = cv2.imread("image.jpg")
gray    = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blurred = cv2.GaussianBlur(gray, (5, 5), 0)
edges   = cv2.Canny(blurred, threshold1=50, threshold2=150)

cv2.imshow("Canny Edges", edges)
cv2.waitKey(0)
```

> **Challenge:** Build a trackbar window with two sliders to tune threshold1 and threshold2 in real time.

---

### Exercise 15 — Laplacian edge detection
**Objective:** Apply the Laplacian operator and compare with Canny.

Key functions: `cv2.Laplacian()`

```python
import cv2

img      = cv2.imread("image.jpg")
gray     = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blurred  = cv2.GaussianBlur(gray, (3, 3), 0)
laplace  = cv2.Laplacian(blurred, cv2.CV_64F)

import numpy as np
laplace = np.uint8(np.absolute(laplace))
cv2.imshow("Laplacian", laplace)
cv2.waitKey(0)
```

---

## Section 5 — Thresholding

### Exercise 16 — Simple threshold
**Objective:** Apply binary threshold to a grayscale image. Try THRESH_BINARY and THRESH_BINARY_INV.

Key functions: `cv2.threshold()`

```python
import cv2

img  = cv2.imread("image.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

_, binary     = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
_, binary_inv = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY_INV)

cv2.imshow("Binary", binary)
cv2.imshow("Binary Inv", binary_inv)
cv2.waitKey(0)
```

---

### Exercise 17 — Otsu's threshold
**Objective:** Let OpenCV automatically find the best threshold value using Otsu's method.

Key functions: `cv2.THRESH_OTSU`

```python
import cv2

img  = cv2.imread("image.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

_, otsu = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
cv2.imshow("Otsu", otsu)
cv2.waitKey(0)
```

---

### Exercise 18 — Adaptive threshold
**Objective:** Apply adaptive thresholding. Compare result with global threshold on a non-uniform lighting image.

Key functions: `cv2.adaptiveThreshold()`

```python
import cv2

img  = cv2.imread("image.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

adaptive = cv2.adaptiveThreshold(
    gray, 255,
    cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
    cv2.THRESH_BINARY,
    blockSize=11,
    C=2
)
cv2.imshow("Adaptive Threshold", adaptive)
cv2.waitKey(0)
```

---

## Section 6 — Contours

### Exercise 19 — Find and draw contours
**Objective:** Threshold an image, find all contours, and draw them on the original image.

Key functions: `cv2.findContours()`, `cv2.drawContours()`

```python
import cv2

img    = cv2.imread("image.jpg")
gray   = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
_, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
output = img.copy()
cv2.drawContours(output, contours, -1, (0, 255, 0), 2)

print(f"Found {len(contours)} contours")
cv2.imshow("Contours", output)
cv2.waitKey(0)
```

---

### Exercise 20 — Bounding box around objects
**Objective:** Draw a bounding rectangle around each detected contour.

Key functions: `cv2.boundingRect()`

```python
import cv2

img  = cv2.imread("image.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
_, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
output = img.copy()

for cnt in contours:
    if cv2.contourArea(cnt) > 500:           # filter small noise
        x, y, w, h = cv2.boundingRect(cnt)
        cv2.rectangle(output, (x, y), (x+w, y+h), (0, 0, 255), 2)

cv2.imshow("Bounding Boxes", output)
cv2.waitKey(0)
```

---

## Section 7 — Color Spaces

### Exercise 21 — Explore HSV color space
**Objective:** Convert an image to HSV and split into H, S, V channels. Display each.

Key functions: `cv2.COLOR_BGR2HSV`, `cv2.split()`

```python
import cv2

img = cv2.imread("image.jpg")
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
h, s, v = cv2.split(hsv)

cv2.imshow("Hue",        h)
cv2.imshow("Saturation", s)
cv2.imshow("Value",      v)
cv2.waitKey(0)
```

---

### Exercise 22 — Color masking
**Objective:** Isolate a specific color (e.g. red or green) from an image using HSV range masking.

Key functions: `cv2.inRange()`, `cv2.bitwise_and()`

```python
import cv2
import numpy as np

img = cv2.imread("image.jpg")
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# Mask for green color
lower_green = np.array([40,  40,  40])
upper_green = np.array([80, 255, 255])

mask   = cv2.inRange(hsv, lower_green, upper_green)
result = cv2.bitwise_and(img, img, mask=mask)

cv2.imshow("Mask",   mask)
cv2.imshow("Result", result)
cv2.waitKey(0)
```

> **Challenge:** Use trackbars to adjust HSV range values interactively.

---

## Mini Projects

### Project A — Image histogram viewer
Plot the grayscale histogram of an image using matplotlib.

```python
import cv2
import matplotlib.pyplot as plt

img  = cv2.imread("image.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

plt.figure(figsize=(10, 4))
plt.subplot(1, 2, 1)
plt.imshow(gray, cmap="gray")
plt.title("Image")

plt.subplot(1, 2, 2)
plt.hist(gray.ravel(), bins=256, range=[0, 256], color="gray")
plt.title("Histogram")
plt.show()
```

---

### Project B — Live webcam edge detector
Capture from webcam and apply Canny in real time.

```python
import cv2

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray    = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    edges   = cv2.Canny(blurred, 50, 150)

    cv2.imshow("Webcam edges", edges)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
```

---

### Project C — Object color counter
Count how many distinct colored objects appear in an image.

Steps to implement:
1. Convert to HSV
2. Create masks for each target color
3. Find contours in each mask
4. Count and label them on the image

---

## Quick Reference

| Function | Purpose |
|---|---|
| `cv2.imread(path)` | Load image from disk |
| `cv2.imshow(name, img)` | Display image in window |
| `cv2.imwrite(path, img)` | Save image to disk |
| `cv2.cvtColor(img, flag)` | Convert color space |
| `cv2.resize(img, size)` | Resize image |
| `cv2.flip(img, code)` | Flip image |
| `cv2.blur(img, ksize)` | Average blur |
| `cv2.GaussianBlur(img, ksize, sigma)` | Gaussian blur |
| `cv2.medianBlur(img, k)` | Median blur |
| `cv2.bilateralFilter(img, d, sc, ss)` | Bilateral filter |
| `cv2.filter2D(img, ddepth, kernel)` | Custom kernel |
| `cv2.Canny(img, t1, t2)` | Canny edge detection |
| `cv2.Sobel(img, ddepth, dx, dy)` | Sobel gradient |
| `cv2.threshold(img, thresh, max, type)` | Global threshold |
| `cv2.adaptiveThreshold(...)` | Adaptive threshold |
| `cv2.findContours(img, mode, method)` | Find contours |
| `cv2.drawContours(img, contours, ...)` | Draw contours |
| `cv2.inRange(hsv, lower, upper)` | Color range mask |

---

*Total: 22 exercises + 3 mini projects across 7 sections.*
import numpy as np
import cv2

img = cv2.imread('assets/chess_board.png')
img = cv2.resize(img, (0,0), fx=1.5, fy=1.5)

# grayscale image:-  Means Black and White image
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) # Converts the image from BGR color to Grayscale color,So that the corner detection algorithm can work properly or smoothly.

# cv2.goodFeaturesToTrack(image, maxCorners, qualityLevel, minDistance)

# This function detects important corners in the grayscale image
corners = cv2.goodFeaturesToTrack(gray, 100, 0.01, 10)

# Converts the detected corner coordinates to integer values from floating-point values
corners = np.int32(corners)

for corner in corners:
    x, y = corner.ravel() # ravel() converts the corner coordinates into a 1D array
    cv2.circle(img, (x,y), 5, (255,0,0), -1) # Draws a Blue circle at each detected corner with a radius of 5 pixels and filled with color (-1 thickness means filled)


# Drawing the lines connecting every detected corner with every other detected corner in the chess board image
for i in range(len(corners)):
    for j in range(i+1, len(corners)):
        x1, y1 = corners[i].ravel()
        x2, y2 = corners[j].ravel()
        cv2.line(img, (x1,y1), (x2,y2), (0,255,0), 1) # Draws a Green line connecting the two corners with a thickness of 1 pixel


cv2.imshow('Chess Board', img)
cv2.waitKey(0)
cv2.destroyAllWindows()


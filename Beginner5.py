import numpy as np
import cv2

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    width = int(cap.get(3))
    height = int(cap.get(4))

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV) # Converts the image from BGR color space to HSV color space 
    
    lower_blue = np.array([110,50,50]) # Lower bound of blue color in HSV
    upper_blue = np.array([130,255,255]) # Upper bound of blue color in HSV

    mask = cv2.inRange(hsv, lower_blue, upper_blue) # Creates a binary mask where the blue color is white and the rest is black

    result = cv2.bitwise_and(frame, frame, mask=mask) # Applies the mask to the original image to extract the blue color

    cv2.imshow('Mask', mask)
    cv2.imshow('Result', result)

    if cv2.waitKey(1) == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()        
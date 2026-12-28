import numpy as np
import cv2

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    width = int(cap.get(3))
    height = int(cap.get(4))

    img = cv2.line(frame, (0,0), (width,height), (255,0,0), 10) # Draws a blue line from top-left to bottom-right with the thickness of 10 pixels
    img = cv2.line(img, (0,height), (width,0), (0,255,0), 10) # Draws a green line from bottom-left to top-right with the thickness of 10 pixels
    img = cv2.rectangle(img, (100,100), (200,200), (0,0,255), 10) # Draws a red rectangle from (100,100) to (200,200) with the thickness of 10 pixels
    img = cv2.circle(img, (width//2,height//2), 100, (255,255,0), -1) # Draws a yellow circle at the center of the image with the radius of 100 pixels and filled with color (-1 thickness means filled)

    font = cv2.FONT_HERSHEY_SIMPLEX
    img = cv2.putText(img, 'Sumit is Great!', (50,150), font, 2, (255,255,255), 5, cv2.LINE_AA) # Writes the text 'Sumit is Great!' at (50,150) with the font size of 2 and the thickness of 5 pixels

    cv2.imshow('Image', img)

    if cv2.waitKey(1) == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()
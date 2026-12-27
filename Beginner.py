import cv2

img = cv2.imread('assets/photo.png', -1)

#   1 :-  cv2.IMREAD_COLOR  :- Loads the image in color format, Transparency is removed

#   0 :-  cv2.IMREAD_GRAYSCALE :- Loads the image in black and white,
#                               Useful for image processing and edge detection

#  -1:-  cv2.IMREAD_UNCHANGED :- Loads the image in original format
#                               Preserves transparency if available


img = cv2.resize(img, (0,0), fx=2, fy=2)  # Doubles the size of the image
img = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE) # Rotates the image 90 degrees clockwise


cv2.imwrite('assets/photo_resized.png', img) #Saves the image after write operations in a new file



cv2.imshow('Image', img)   #Display of the image window
cv2.waitKey(0)             #wait for infinite times until any key is been pressed
cv2.destroyAllWindows()    #Afte the key is been pressed,It will close the image window


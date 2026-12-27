import cv2
import random

img = cv2.imread('assets/photo.png', -1)
img = cv2.resize(img, (0,0), fx=2, fy=2) # Doubles the size of the image

# We will do some operations inside the image using  numpy 


# numpy is a library which allows us to perform optimized operations on the image array.


# In open cv, we have to follow BGR format instead of RGB format.
# [Blue, Green, Red]
# Value of each channel is from 0 to 255
# 0-> Black , 255-> White
# Value in each channel represents the intensity of that channel in the pixel.

# Ex:- [255,0,0]:-  The entire image is blue in color
# Ex:- [128,0,0]:- The entire image is dark blue in color

print(img.shape[0])  #No of rows in the image
print(img.shape[1])  #No of columns in the image
print(img.size)      #No of pixels or elements in the image

for i in range(100):
    for j in range(img.shape[1]):
        img[i][j] = [random.randint(0,255), random.randint(0,255), random.randint(0,255)]  # Randomly changing the color of the first 100 rows of the image


tag = img[100:200, 100:200]
img[0:100, 0:100] = tag # Copying the pixel values of the image from one region and pasting it to another region of the image        

cv2.imwrite('assets/photo_resized2.png', img)

cv2.imshow('Image', img) 
cv2.waitKey(0)
cv2.destroyAllWindows()        
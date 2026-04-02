from __future__ import print_function
import cv2

# read the image
image = cv2.imread('2.jpg')

# save the image in a new path "newimage.jpg"
cv2.imwrite("2.jpg", image)

# numpy array for the image details
print("height: {} pixels".format(image.shape[0]))
print("width: {} pixels".format(image.shape[1]))
print("channels: {}".format(image.shape[2]))

# display the image
cv2.imshow("2.jpg", image)
cv2.waitKey(0)
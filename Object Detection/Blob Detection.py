import cv2

blobs = cv2.imread('Classwork\Images\Blobs.jpeg')

cv2.imshow('Blobs', blobs)
cv2.waitKey(0)


cv2.destroyAllWindows()
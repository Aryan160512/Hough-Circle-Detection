import cv2, numpy

coins = cv2.imread('Classwork\Object Detection\coin.png')
greyCoins = cv2.cvtColor(coins, cv2.COLOR_BGR2GRAY)
blurredCoins = cv2.GaussianBlur(greyCoins, (7, 7), 1.5)

#Circle Detection using Hough Circle
circles = cv2.HoughCircles(blurredCoins, cv2.HOUGH_GRADIENT, dp = 1, minDist = 100, param1 = 170, param2 = 75, minRadius = 10, maxRadius = 100)
if circles is not None:
    circles = numpy.uint16(circles)

    for x, y, r in circles[0]:
        cv2.circle(coins, (x, y), r, (0, 0, 255), 5)
        cv2.circle(coins, (x, y), 3, (0, 255, 0), 5)

    
cv2.imshow('Coins', coins)
cv2.waitKey(0)

cv2.destroyAllWindows()
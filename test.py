from barcode import detectandDecode
from APICalls import getName
from databaseManager import *
from camera import *
import cv2

img = cv2.imread("frame.png")

frame = cv2.filter2D(img, -1, np.array([[0, -1, 0],
                                        [-1, 4.2, -1],
                                        [0, -1, 0]]))

frame = cv2.filter2D(frame, -1, np.array([[0, -0.5, 0],
                                          [-0.5, 5, -0.5],
                                          [0, -0.5, 0]]))

cv2.namedWindow('frame')
cv2.imshow('frame', frame)
cv2.waitKey(0)
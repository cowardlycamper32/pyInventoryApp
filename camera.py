import time

import cv2
import numpy as np
from barcode import detectandDecode, detectandDecodeFrame
from APICalls import getName


def initCam(index: int = 0):
    cam = cv2.VideoCapture(index)
    return cam

def getFrame(cam):
    ret, frame = cam.read()
    if ret:
        print("cam functioning")
        cv2.namedWindow('frame')
        cv2.imshow('frame', frame)
        cv2.waitKey(0)

        cv2.imwrite('frame.png', frame)
        time.sleep(1)
        img = cv2.filter2D(frame, -1, np.array([[0, -2, 0], [-1, 6, -1], [0, 0, 0]]))
        cv2.imshow('frame', img)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        return frame

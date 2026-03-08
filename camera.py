import cv2
import numpy as np

cap = cv2.VideoCapture(1) #index 0 for webcam; index 1 for usb camera

while True:
    ret, frame = cap.read() 

    cv2.imshow('frame', frame) #name the camera window

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

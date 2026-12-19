from ultralytics import YOLO
import cv2 as cv
from pathlib import Path

IMAGE_FILE = Path(__file__).resolve().parent / "output.png" 


# live video inference will come later
# model = YOLO("yolov8n")
# r = model.predict(source=0,show=True)
# print(r)

def picture():

    cap = cv.VideoCapture(0) # initializing a capture object

    if not cap.isOpened(): # if the camera can be opened
        print("Cannot open camera") 
        exit()

    while True:

        ret, frame = cap.read() # reads the camera frame by frame

        if not ret:
            print("Can't receive frame (Stream ended). Exiting...")
            break

        cv.imshow("Camera Frame", frame)
        
        key = cv.waitKey(1) & 0xFF # only define the wait key once per loop or it will slow the 
        if key == ord('c'):
            cv.imwrite(IMAGE_FILE, frame)
            print("image captured")
            break

        elif key == ord("q"):
            break

    cap.release()
    cv.destroyAllWindows()

    return IMAGE_FILE


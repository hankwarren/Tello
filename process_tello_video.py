import cv2
from djitellopy import tello # type: ignore
import time

def process_tello_video(drone):
    while True:
        frame = drone.get_frame_read().frame
        cv2.imshow("Frame", frame)
        if cv2.waitKey(15) & 0xff == ord('q'):
            break
        cv2.destroyAllWindows() drone.end()








    main()

# example of threading to get the streamming to work.
# threading was necessary for this

import threading
from djitellopy import Tello
import cv2
import time

stream_ready = threading.Event()

def flight_routine(drone):
    print("Waiting for event")
    stream_ready.wait()
    print("Event signaled for video stream readiness")

    drone.takeoff()

    drone.move_up(20)

    drone.move_forward(20)
    drone.move_up(20)
    drone.move_back(20)
    drone.move_down(20)

    drone.rotate_clockwise(360)
    time.sleep(2)
    drone.rotate_counter_clockwise(360)
    drone.move_forward(20)
    time.sleep(2)
    drone.land()

def stream_video(drone):
    while True:
        frame = drone.get_frame_read().frame
        elev = drone.get_height()
        frame = cv2.resize(frame, (640,480))

        h, w, chan = frame.shape

        battery = drone.get_battery()
        flight_time = drone.get_flight_time()
        
        frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

        frame = cv2.putText(frame, f"{w} x {h}: {chan} channels", (40, 40),
                        cv2.FONT_HERSHEY_SIMPLEX,
                          1, (255, 0, 0), 2)
        frame = cv2.putText(frame, f"Battery: {battery}", (40, 65),
                        cv2.FONT_HERSHEY_SIMPLEX,
                          1, (0, 255, 0), 2)
        frame = cv2.putText(frame, f"Altitude: {elev} cm", (40, 90),
                        cv2.FONT_HERSHEY_SIMPLEX,
                          1, (0, 0, 255), 2)
        frame = cv2.putText(frame, f"Flight time: {flight_time} seconds", (w - 100, h - 40),
                        cv2.FONT_HERSHEY_SIMPLEX,
                          1, (0, 0, 255), 2)

        cv2.imshow("tello stream", frame)

        if not stream_ready.is_set():
            stream_ready.set()

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cv2.destroyAllWindows()

def main():
    drone = Tello()
    
    drone.connect()
    print(f"Battery: {drone.get_battery()}%")
    #version = drone.query_sdk_version()
    #print(f"firmware version: {version}")

    drone.streamon()

    #flight_thread = threading.Thread(target=flight_routine, args=(drone,))
    stream_thread = threading.Thread(target=stream_video, args=(drone,))
    stream_thread.daemon = True

    #flight_thread.start()
    stream_thread.start()

    #flight_thread.join()
    #stream_thread.join()

    # flight routine runs on the main thread. The above code separates into
    # 2 threads. I am not sure which approach is better.
    flight_routine(drone)

    drone.reboot()
    
if __name__ == "__main__":
    main()
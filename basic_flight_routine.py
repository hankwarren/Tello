from djitellopy import tello

def basic_flight_routine(drone):
    drone.connect()
    drone.takeoff()
    drone.rotate_clockwise(360)
    drone.flip_right()
    drone.move_up(40)
    drone.move_forward(20)
    drone.move_left(20)
    drone.move_left(20)
    drone.rotate_counter_clockwise(360)
    drone.land()
    #drone.reboot()
    drone.end()

def main():
    drone = tello.Tello()
    basic_flight_routine(drone)

if __name__ == "__main__":
    main()

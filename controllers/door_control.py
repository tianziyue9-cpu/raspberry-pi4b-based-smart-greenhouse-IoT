import time
from actuators import servo

LOCK_ANGLE = 0
UNLOCK_ANGLE = 90
OPEN_DURATION = 5.0


def lock_door(door_servo):
    servo.set_angle(door_servo, LOCK_ANGLE)


def unlock_door(door_servo):
    servo.set_angle(door_servo, UNLOCK_ANGLE)


# Open door and record closing deadline
def open_door(door_servo):
    unlock_door(door_servo)
    close_time = time.monotonic() + OPEN_DURATION
    return close_time


# Check whether the door should close
def update_door(door_servo, close_time):
    if close_time is not None:
        if time.monotonic() >= close_time:
            lock_door(door_servo)
            return None

    return close_time
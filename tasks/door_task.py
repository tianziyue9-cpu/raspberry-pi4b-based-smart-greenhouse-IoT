from queue import Empty

from actuators import servo
from controllers import door_control


def door_task(stop_event, system_state, door_queue):

    door_servo = None
    door_close_time = None

    try:
        # Initialize servo
        door_servo = servo.init_servo(12)

        # Set initial door position
        door_control.lock_door(door_servo)
        system_state.update_door("CLOSED")

        while not stop_event.is_set():

            # Receive door command
            try:
                command = door_queue.get_nowait()

            except Empty:
                command = None

            # Process open request
            if command == "OPEN":
                if door_close_time is None:

                    door_close_time = door_control.open_door(
                        door_servo
                    )

                    system_state.update_door("OPEN")

                    print("Door opened")

            # Check automatic closing
            if door_close_time is not None:

                door_close_time = door_control.update_door(
                    door_servo,
                    door_close_time
                )

                if door_close_time is None:
                    system_state.update_door("CLOSED")
                    print("Door closed")

            stop_event.wait(0.1)

    finally:
        try:
            if door_servo is not None:
                door_control.lock_door(door_servo)
                stop_event.wait(0)  # No blocking wait
        finally:
            system_state.update_door("UNKNOWN")

            if door_servo is not None:
                servo.close_servo(door_servo)
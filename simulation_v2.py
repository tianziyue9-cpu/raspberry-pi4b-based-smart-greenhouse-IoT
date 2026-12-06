import time
import threading
import multiprocessing

from queue import Empty, Full

from core.system_state import SystemState

from controllers.temperature_control import hysteresis_control
from controllers.light_control import proportional_light_control


# Simulated temperature thread
def mock_temperature_task(stop_event, system_state):

    temperature = 25.0
    humidity = 60.0
    fan_state = False

    while not stop_event.is_set():

        fan_state = hysteresis_control(
            temperature, fan_state
        )

        system_state.update_temperature(
            temperature, humidity, fan_state
        )

        if fan_state:
            temperature -= 0.5
        else:
            temperature += 0.4

        stop_event.wait(0.5)


# Simulated light thread
def mock_light_task(stop_event, system_state):

    lux = 200.0

    while not stop_event.is_set():

        brightness = proportional_light_control(lux)

        system_state.update_light(lux, brightness)

        lux += 30

        if lux > 700:
            lux = 100.0

        stop_event.wait(1.0)


# Simulated door thread
def mock_door_task(stop_event, system_state, door_queue):

    close_time = None

    system_state.update_door("CLOSED")

    while not stop_event.is_set():

        try:
            command = door_queue.get_nowait()
        except Empty:
            command = None

        if command == "OPEN" and close_time is None:

            system_state.update_door("OPEN")

            close_time = time.monotonic() + 5

            print("[Door] Opened")

        if close_time is not None:

            if time.monotonic() >= close_time:

                system_state.update_door("CLOSED")

                close_time = None

                print("[Door] Closed")

        stop_event.wait(0.1)


# Simulated vision process
def mock_vision_task(stop_event, door_queue):

    while not stop_event.is_set():

        if stop_event.wait(8):
            break

        try:
            door_queue.put_nowait("OPEN")
            print("[Vision] Access granted", flush=True)

        except Full:
            print("[Vision] Queue full", flush=True)


# Main system manager
def main():

    system_state = SystemState()

    stop_event = threading.Event()

    ctx = multiprocessing.get_context("spawn")

    vision_stop_event = ctx.Event()

    door_queue = ctx.Queue(maxsize=1)

    threads = [

        threading.Thread(
            target=mock_temperature_task,
            args=(stop_event, system_state)
        ),

        threading.Thread(
            target=mock_light_task,
            args=(stop_event, system_state)
        ),

        threading.Thread(
            target=mock_door_task,
            args=(stop_event, system_state, door_queue)
        )
    ]

    vision_process = ctx.Process(
        target=mock_vision_task,
        args=(vision_stop_event, door_queue)
    )

    started_threads = []
    vision_started = False

    try:

        vision_process.start()
        vision_started = True

        for thread in threads:
            thread.start()
            started_threads.append(thread)

        start_time = time.monotonic()

        while time.monotonic() - start_time < 30:

            if any(not t.is_alive() for t in started_threads):
                raise RuntimeError("Thread stopped unexpectedly")

            if not vision_process.is_alive():
                raise RuntimeError("Vision process stopped unexpectedly")

            snapshot = system_state.get_snapshot()

            print(snapshot)

            stop_event.wait(1)

    except KeyboardInterrupt:

        print("Simulation interrupted")

    finally:

        stop_event.set()
        vision_stop_event.set()

        for thread in started_threads:
            thread.join()

        if vision_started:
            vision_process.join()

        door_queue.close()
        door_queue.join_thread()

        print("Simulation completed")


if __name__ == "__main__":
    main()
import threading
import multiprocessing
import time

from core.system_state import SystemState

from tasks.temperature_task import temperature_task
from tasks.light_task import light_task
from tasks.door_task import door_task
from tasks.status_task import status_task
from tasks.vision_task import vision_task


# Vision can be enabled after hardware setup
ENABLE_VISION = False


def main():

    # Initialize shared system state
    system_state = SystemState()

    # Thread stop event
    stop_event = threading.Event()

    # Multiprocessing context
    ctx = multiprocessing.get_context("spawn")

    # Process stop event
    vision_stop_event = ctx.Event()

    # Inter-process communication queue
    door_queue = ctx.Queue(maxsize=1)

    # Create temperature thread
    temperature_thread = threading.Thread(
        name="TemperatureThread",
        target=temperature_task,
        args=(stop_event, system_state)
    )

    # Create light thread
    light_thread = threading.Thread(
        name="LightThread",
        target=light_task,
        args=(stop_event, system_state)
    )

    # Create door thread
    door_thread = threading.Thread(
        name="DoorThread",
        target=door_task,
        args=(stop_event, system_state, door_queue)
    )

    # Create status thread
    status_thread = threading.Thread(
        name="StatusThread",
        target=status_task,
        args=(stop_event, system_state)
    )

    threads = [
        temperature_thread,
        light_thread,
        door_thread,
        status_thread
    ]

    # Create vision process
    vision_process = None

    if ENABLE_VISION:
        vision_process = ctx.Process(
            name="VisionProcess",
            target=vision_task,
            args=(vision_stop_event, door_queue)
        )

    started_threads = []
    vision_started = False

    try:

        print("Smart Greenhouse System v0.2.0")
        print("Starting system...")

        # Start vision process
        if vision_process is not None:
            vision_process.start()
            vision_started = True
            print("Vision process started")

        # Start control threads
        for thread in threads:
            thread.start()
            started_threads.append(thread)
            print(f"{thread.name} started")

        # Main supervision loop
        while not stop_event.is_set():

            # Monitor thread health
            for thread in started_threads:

                if not thread.is_alive():
                    raise RuntimeError(
                        f"{thread.name} stopped unexpectedly"
                    )

            # Monitor vision process health
            if vision_started:

                if not vision_process.is_alive():
                    raise RuntimeError(
                        "Vision process stopped unexpectedly"
                    )

            stop_event.wait(1.0)

    except KeyboardInterrupt:

        print("\nShutdown requested")

    except Exception as e:

        system_state.update_fault(True)
        print(f"System error: {e}")
        raise

    finally:

        print("Stopping system...")

        # Send stop signals
        stop_event.set()
        vision_stop_event.set()

        # Wait for vision process
        if vision_started:

            vision_process.join(timeout=5)

            if vision_process.is_alive():
                vision_process.terminate()
                vision_process.join()

            print("Vision process stopped")

        # Wait for control threads
        for thread in started_threads:
            thread.join()
            print(f"{thread.name} stopped")

        # Release queue resources
        door_queue.close()
        door_queue.join_thread()

        print("System shutdown completed")


if __name__ == "__main__":
    main()
import time
from actuators import led


TEMPERATURE_TIMEOUT = 10.0
LIGHT_TIMEOUT = 5.0
STARTUP_GRACE_PERIOD = 10.0


def status_task(stop_event, system_state):

    red_led = None
    green_led = None

    start_time = time.monotonic()

    try:
        # Initialize status LEDs
        red_led = led.init_led(17)
        green_led = led.init_led(27)

        led.turn_off(red_led)
        led.turn_off(green_led)

        while not stop_event.is_set():

            snapshot = system_state.get_snapshot()

            current_time = time.monotonic()

            temperature_time = snapshot["temperature_update_time"]
            light_time = snapshot["light_update_time"]

            # Check sensor data timeouts
            temperature_fault = (
                temperature_time is None
                or current_time - temperature_time
                >= TEMPERATURE_TIMEOUT
            )

            light_fault = (
                light_time is None
                or current_time - light_time
                >= LIGHT_TIMEOUT
            )

            # Allow hardware initialization
            starting = (
                current_time - start_time
                < STARTUP_GRACE_PERIOD
            )

            if starting and (
                temperature_time is None
                or light_time is None
            ):
                led.turn_off(red_led)
                led.turn_off(green_led)

            else:
                system_fault = (
                    temperature_fault or light_fault
                )

                system_state.update_fault(system_fault)

                if system_fault:
                    led.turn_off(green_led)
                    led.turn_on(red_led)

                else:
                    led.turn_off(red_led)
                    led.turn_on(green_led)

            stop_event.wait(1.0)

    finally:
        try:
            if red_led is not None:
                led.close_led(red_led)
        finally:
            if green_led is not None:
                led.close_led(green_led)
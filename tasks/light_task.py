from sensors import bh1750_sensor
from actuators import grow_light
from controllers.light_control import proportional_light_control


def light_task(stop_event, system_state):

    bus = None
    plant_light = None

    try:
        # Initialize hardware
        bus = bh1750_sensor.init_bh1750()
        plant_light = grow_light.init_grow_light(19)

        while not stop_event.is_set():

            try:
                # Read light intensity
                lux = bh1750_sensor.read_bh1750(bus)

                # Calculate proportional control output
                brightness = proportional_light_control(lux)

                # Control grow light
                grow_light.set_brightness(
                    plant_light, brightness
                )

                # Update system state
                system_state.update_light(lux, brightness)

                # Display results
                print(f"Light Level: {lux:.2f} lux")
                print(f"Grow Light: {brightness * 100:.1f}%")

            except OSError as e:
                print(f"BH1750 Error: {e}")

            stop_event.wait(1.0)

    finally:
        # Release hardware resources
        try:
            if plant_light is not None:
                grow_light.close_grow_light(plant_light)
        finally:
            if bus is not None:
                bh1750_sensor.close_bh1750(bus)
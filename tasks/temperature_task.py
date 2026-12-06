from sensors import dht22_sensor
from actuators import fan
from controllers.temperature_control import hysteresis_control


def temperature_task(stop_event, system_state):

    dht = None
    cooling_fan = None
    fan_state = False

    try:
        # Initialize hardware
        dht = dht22_sensor.init_dht22()
        cooling_fan = fan.init_fan(18)

        while not stop_event.is_set():

            try:
                # Read sensor data
                temperature, humidity = \
                    dht22_sensor.read_dht22(dht)

                # Calculate control output
                fan_state = hysteresis_control(
                    temperature, fan_state
                )

                # Control fan
                if fan_state:
                    fan.turn_on(cooling_fan)
                else:
                    fan.turn_off(cooling_fan)

                # Update system state
                system_state.update_temperature(
                    temperature, humidity, fan_state
                )

                # Display results
                print(f"Temperature: {temperature:.2f} C")
                print(f"Humidity: {humidity:.2f}%")
                print(f"Fan: {'ON' if fan_state else 'OFF'}")

            except RuntimeError as e:
                print(f"DHT22 Error: {e}")

            stop_event.wait(2.5)

    finally:
        # Release hardware resources
        try:
            if cooling_fan is not None:
                fan.close_fan(cooling_fan)
        finally:
            if dht is not None:
                dht22_sensor.close_dht22(dht)
import time

from sensors import dht22_sensor
from sensors import bh1750_sensor

from actuators import led
from actuators import fan
from actuators import grow_light

from controllers.temperature_control import hysteresis_control
from controllers.light_control import proportional_light_control

def main():
    dht = None
    bus = None
    red_led = None
    green_led = None
    cooling_fan = None
    fan_state = False
    plant_light = None

    try:
        # Initialize sensors
        dht = dht22_sensor.init_dht22()
        bus = bh1750_sensor.init_bh1750()
        # Initialize led
        red_led = led.init_led(17)
        green_led = led.init_led(27)
        cooling_fan = fan.init_fan(18)
        plant_light = grow_light.init_grow_light(19)

        print("Starting sensor readings...")

        while True:

            # Read DHT22
            try:
                temperature, humidity = dht22_sensor.read_dht22(dht)

                print(f"Temperature: {temperature:.2f} °C")
                print(f"Humidity: {humidity:.2f} %")
                
                fan_state = hysteresis_control(temperature, fan_state)

                if fan_state:
                    fan.turn_on(cooling_fan)
                else:
                    fan.turn_off(cooling_fan)

                print(f"Fan: {'ON' if fan_state else 'OFF'}")

            except RuntimeError as e:
                print(f"Error reading DHT22: {e}")

            
            # Read BH1750
            try:
                lux = bh1750_sensor.read_bh1750(bus)

                print(f"Light Level: {lux:.2f} lux")

                # Proportional light control
                brightness = proportional_light_control(lux)

                grow_light.set_brightness(plant_light, brightness)

                print(f"Grow Light: {brightness * 100:.1f}%")

            except OSError as e:
                print(f"Error reading BH1750: {e}")

            time.sleep(2.5)

    except KeyboardInterrupt:
        print("System stopped.")

    finally:
        if dht is not None:
            dht22_sensor.close_dht22(dht)

        if bus is not None:
            bh1750_sensor.close_bh1750(bus)

        if red_led is not None:
            led.close_led(red_led)

        if green_led is not None:
            led.close_led(green_led)
            
        if cooling_fan is not None:
            fan.close_fan(cooling_fan)
            
        if plant_light is not None:
            grow_light.close_grow_light(plant_light)

if __name__ == "__main__":
    main()
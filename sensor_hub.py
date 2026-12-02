import board
import adafruit_dht
import smbus2
import time

dht = adafruit_dht.DHT22(board.D4 , use_pulseio=False)  # Initialize DHT22 sensor on GPIO pin D4
bus = smbus2.SMBus(1)  # Initialize I2C bus (1 for Raspberry Pi)
BH1750 = 0x23  # I2C address of BH1750 sensor

print("Starting sensor readings...")

while True:
    try:
        # Read temperature and humidity from DHT22
        temperature = dht.temperature
        humidity = dht.humidity

        # Read light level from BH1750
        data = bus.read_i2c_block_data(BH1750, 0x10, 2)  # Read 2 bytes of data from BH1750
        light_level = (data[0] << 8) | data[1]  # Combine the two bytes into a single value

        # Print the readings
        print(f"Temperature: {temperature:.2f} °C")
        print(f"Humidity: {humidity:.2f} %")
        print(f"Light Level: {light_level} lux")

    except RuntimeError as e:
        # Handle errors from DHT22 sensor
        print(f"Error reading DHT22 sensor: {e}")
    except Exception as e:
        # Handle other exceptions
        print(f"An error occurred: {e}")

    time.sleep(2)  # Wait for 2 seconds before the next reading
	

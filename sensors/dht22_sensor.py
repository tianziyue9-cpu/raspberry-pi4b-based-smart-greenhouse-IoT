import board
import adafruit_dht

# Initialize DHT22
def init_dht22():
    dht = adafruit_dht.DHT22(board.D4, use_pulseio=False)
    return dht


# Read temperature and humidity
def read_dht22(dht):
    temperature = dht.temperature
    humidity = dht.humidity
    return temperature, humidity


# Release sensor resources
def close_dht22(dht):
    dht.exit()
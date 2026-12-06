import threading
import time

class SystemState:

    def __init__(self):

        self.lock = threading.Lock()

        self.temperature = None
        self.humidity = None
        self.lux = None

        self.fan_state = False
        self.light_brightness = 0.0
        self.door_state = "UNKNOWN"

        self.system_fault = False

        self.temperature_update_time = None
        self.light_update_time = None

    # Update temperature and fan data
    def update_temperature(self, temperature,
                           humidity, fan_state):

        with self.lock:
            self.temperature = temperature
            self.humidity = humidity
            self.fan_state = fan_state

            self.temperature_update_time = time.monotonic()

    # Update light data
    def update_light(self, lux, brightness):

        with self.lock:
            self.lux = lux
            self.light_brightness = brightness

            self.light_update_time = time.monotonic()

    # Update door command state
    def update_door(self, door_state):

        with self.lock:
            self.door_state = door_state

    # Update fault state
    def update_fault(self, fault):

        with self.lock:
            self.system_fault = fault

    # Get complete system state
    def get_snapshot(self):

        with self.lock:
            return {
                "temperature": self.temperature,
                "humidity": self.humidity,
                "lux": self.lux,
                "fan_state": self.fan_state,
                "light_brightness": self.light_brightness,
                "door_state": self.door_state,
                "system_fault": self.system_fault,
                "temperature_update_time": self.temperature_update_time,
                "light_update_time": self.light_update_time,
            }
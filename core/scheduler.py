import time


class PeriodicTask:

    def __init__(self, interval):
        self.interval = interval
        self.last_time = time.monotonic()

    def is_ready(self):
        current_time = time.monotonic()

        if current_time - self.last_time >= self.interval:
            self.last_time = current_time
            return True

        return False
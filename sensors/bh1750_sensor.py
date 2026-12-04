import smbus2
import time

BH1750 = 0x23


# Initialize BH1750
def init_bh1750():
    bus = smbus2.SMBus(1)
    bus.write_byte(BH1750, 0x10)
    time.sleep(0.2)
    return bus


# Read light level
def read_bh1750(bus):
    msg = smbus2.i2c_msg.read(BH1750, 2)
    bus.i2c_rdwr(msg)
    data = list(msg)

    light_level = (data[0] << 8) | data[1]
    lux = light_level / 1.2

    return lux


# Release I2C resources
def close_bh1750(bus):
    bus.close()
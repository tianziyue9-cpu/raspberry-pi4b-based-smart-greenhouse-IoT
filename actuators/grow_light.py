from gpiozero import PWMOutputDevice


def init_grow_light(pin, frequency=500):
    light = PWMOutputDevice(
        pin,
        frequency=frequency,
        initial_value=0
    )
    return light


def set_brightness(light, duty):
    duty = max(0, min(1, duty))
    light.value = duty


def get_brightness(light):
    return light.value


def turn_off(light):
    light.off()


def close_grow_light(light):
    light.off()
    light.close()
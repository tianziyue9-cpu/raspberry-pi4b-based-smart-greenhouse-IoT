from gpiozero import LED


# Initialize LED
def init_led(pin):
    led = LED(pin)
    return led


# Turn on LED
def turn_on(led):
    led.on()


# Turn off LED
def turn_off(led):
    led.off()


# Get LED status
def get_status(led):
    return led.value


# Toggle LED status
def toggle_led(led):
    led.toggle()


# Release GPIO resources
def close_led(led):
    led.close()
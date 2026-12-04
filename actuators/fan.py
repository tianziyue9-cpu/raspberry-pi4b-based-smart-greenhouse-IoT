from gpiozero import OutputDevice


# Initialize fan
def init_fan(pin):
    fan = OutputDevice(pin, initial_value=False)
    return fan


# Start fan
def turn_on(fan):
    fan.on()


# Stop fan
def turn_off(fan):
    fan.off()


# Get fan command status
def get_status(fan):
    return fan.value


# Release GPIO resources
def close_fan(fan):
    fan.off()
    fan.close()
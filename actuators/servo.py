from gpiozero import AngularServo


# Initialize servo
def init_servo(pin):
    servo = AngularServo(
        pin,
        initial_angle=0,
        min_angle=0,
        max_angle=180,
        min_pulse_width=0.001,
        max_pulse_width=0.002,
        frame_width=0.02
    )
    return servo


# Set servo angle
def set_angle(servo, angle):
    angle = max(0, min(180, angle))
    servo.angle = angle


# Get commanded angle
def get_angle(servo):
    return servo.angle


# Release GPIO resources
def close_servo(servo):
    servo.close()
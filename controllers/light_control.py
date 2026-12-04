# Proportional Control
def proportional_light_control(lux, target=500, kp=0.002):
    error = target - lux
    output = kp * error
    output = max(0, min(1, output))
    return output
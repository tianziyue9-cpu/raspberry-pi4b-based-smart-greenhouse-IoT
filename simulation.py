from controllers.temperature_control import hysteresis_control

# Initial conditions
temperature = 25.0
fan_state = False

# Environment parameters
heating_rate = 0.2
cooling_rate = 0.5
dt = 1

# Simulation loop
for k in range(100):

    # Update controller output
    fan_state = hysteresis_control(temperature, fan_state)

    # Update environment temperature
    if fan_state:
        temperature = temperature + (heating_rate - cooling_rate) * dt
    else:
        temperature = temperature + heating_rate * dt

    # Display simulation results
    print(f"Time: {(k + 1) * dt}s | "
          f"Temperature: {temperature:.2f} °C | "
          f"Fan: {'ON' if fan_state else 'OFF'}")
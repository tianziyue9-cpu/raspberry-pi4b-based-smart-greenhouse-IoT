import time

from core.system_state import SystemState


state = SystemState()

# Initialize sensor data
state.update_temperature(26.0, 60.0, False)
state.update_light(300.0, 0.4)

TEMPERATURE_TIMEOUT = 10.0
LIGHT_TIMEOUT = 5.0

start_time = time.monotonic()

while time.monotonic() - start_time < 15:

    snapshot = state.get_snapshot()

    current_time = time.monotonic()

    temperature_fault = (
        current_time - snapshot["temperature_update_time"]
        >= TEMPERATURE_TIMEOUT
    )

    light_fault = (
        current_time - snapshot["light_update_time"]
        >= LIGHT_TIMEOUT
    )

    system_fault = temperature_fault or light_fault

    state.update_fault(system_fault)

    print(
        f"Time: {current_time - start_time:.1f}s | "
        f"DHT22 Fault: {temperature_fault} | "
        f"BH1750 Fault: {light_fault} | "
        f"System Fault: {system_fault}"
    )

    time.sleep(1)

# Simulate sensor recovery
state.update_temperature(26.5, 61.0, False)
state.update_light(350.0, 0.3)

snapshot = state.get_snapshot()
current_time = time.monotonic()

temperature_fault = (
    current_time - snapshot["temperature_update_time"]
    >= TEMPERATURE_TIMEOUT
)

light_fault = (
    current_time - snapshot["light_update_time"]
    >= LIGHT_TIMEOUT
)

state.update_fault(temperature_fault or light_fault)

print("\nSensors recovered")
print(state.get_snapshot())
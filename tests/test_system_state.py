from core.system_state import SystemState


state = SystemState()

state.update_temperature(29.5, 65.0, True)

state.update_light(200.0, 0.6)

state.update_door("CLOSED")

print(state.get_snapshot())
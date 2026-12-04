def hysteresis_control(temperature, previous_state,
                       upper=28, lower=26):

    if temperature >= upper:
        return True

    elif temperature <= lower:
        return False

    else:
        return previous_state
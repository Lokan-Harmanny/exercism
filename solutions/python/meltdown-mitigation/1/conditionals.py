def is_criticality_balanced(temperature, neutrons_emitted):
    """Verify criticality is balanced.

    Parameters:
        temperature (int or float): The temperature value in kelvin.
        neutrons_emitted (int or float): The number of neutrons emitted per second.

    Returns:
        bool: Is criticality balanced?
    """
 
    correct_temperature = False
    if temperature < 800:
        correct_temperature = True

    enough_neutrons = False
    if neutrons_emitted > 500:
        enough_neutrons = True

    product_is_ok = False
    if temperature * neutrons_emitted < 500000:
        product_is_ok = True
    
    return correct_temperature and enough_neutrons and product_is_ok


def reactor_efficiency(voltage, current, theoretical_max_power):
    """Assess reactor efficiency zone.

    Parameters:
        voltage (int or float): Voltage value.
        current (int or float): Current value.
        theoretical_max_power (int or float): The power level that corresponds to a 100% efficiency.

    Returns:
        str: One of ('green', 'orange', 'red', or 'black').
    """

    generated_power = voltage * current
    efficiency_number = (generated_power / theoretical_max_power) * 100

    efficieny_band = 'black'
    if efficiency_number >= 80:
        efficieny_band = 'green'
    elif efficiency_number >= 60 and efficiency_number <= 80:
        efficieny_band = 'orange'
    elif efficiency_number >= 30 and efficiency_number <= 60:
        efficieny_band = 'red'
    
    return efficieny_band


def fail_safe(temperature, neutrons_produced_per_second, threshold):
    """Assess and return status code for the reactor.

    Parameters:
        temperature (int or float): The value of the temperature in kelvin.
        neutrons_produced_per_second (int or float): The neutron flux.
        threshold (int or float): The threshold for the category.

    Returns:
        str: One of ('LOW', 'NORMAL', 'DANGER').
    """

    measure_for_threshold = temperature * neutrons_produced_per_second
    low_threshold = threshold * 0.9
    high_threshold = threshold * 1.1

    current_state = 'DANGER'
    if measure_for_threshold <= low_threshold:
        current_state = 'LOW'
    elif measure_for_threshold >= low_threshold and measure_for_threshold <= high_threshold:
        current_state = 'NORMAL'

    return current_state

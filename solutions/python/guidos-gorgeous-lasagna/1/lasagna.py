"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""


EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 2

def bake_time_remaining(elapsed_bake_time):
    """Calculate the bake time remaining.

    Parameters:
        elapsed_bake_time (int): The baking time already elapsed.

    Returns:
        int: The remaining bake time (in minutes) derived from 'EXPECTED_BAKE_TIME'.

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake
    based on the `EXPECTED_BAKE_TIME`.
    """

    return EXPECTED_BAKE_TIME - elapsed_bake_time

def preparation_time_in_minutes(number_of_layers):
    """Calculate the time spend preparing.

    Parameters:
        number_of_layers (int): The desired amount of layers.

    Returns:
        int: The amount of layers multiplied by the PREPARATION_TIME.

    Function that takes an amount of layers, and returns the amount of
    time you will spend on the preparation.
    """
    
    return number_of_layers * PREPARATION_TIME

def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate the time elapsed so far.

    Parameters:
        number_of_layers (int): The desired amount of layers.
        elapsed_bake_time (int): The time the recipe has already spend in the oven

    Returns:
        int: The time spend on preparation added to the oven time.

    Function that takes an amount of layers and uses it to calculate the preparation_time.
    This is then added to the time spend baking to return a total time elapsed
    """
    
    preparation_time = preparation_time_in_minutes(number_of_layers)
    return preparation_time + elapsed_bake_time

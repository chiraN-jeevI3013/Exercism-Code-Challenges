"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""


EXPECTED_BAKE_TIME = 40
PREPARATION_TIME: int | None = None

def bake_time_remaining(elapsed_bake_time: int) -> int:
    """Calculate the bake time remaining.

    Parameters:
        elapsed_bake_time (int): The baking time already elapsed.

    Returns:
        int: The remaining bake time (in minutes) derived from 'EXPECTED_BAKE_TIME'.

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake
    based on the `EXPECTED_BAKE_TIME`.
    """

    # If its been in the oven for longer than bake time, then its either ready or overcooked
    # Either case, the the remaining bake time is 0
    if elapsed_bake_time > EXPECTED_BAKE_TIME:
        return 0
    return EXPECTED_BAKE_TIME - elapsed_bake_time


# To avoid the use of magic numbers (see: https://en.wikipedia.org/wiki/Magic_number_(programming)), you should define a PREPARATION_TIME constant.
# You can do that on the line below the 'EXPECTED_BAKE_TIME' constant.
# This will make it easier to do calculations, and make changes to your code.
def preparation_time_in_minutes(number_of_layers: int) -> int:
    """Calculate the total preparation time alone

    Parameters:
        number_of_layers (int): The number of layers in the lasagna
    Returns:
        int: The total preparation time for N layers

    This function takes 1 integer representing the number of layers in the lasagna. It calculates
    the total preparation time, considering each layer takes 2mins for preparation.
    """
    PREPARATION_TIME = number_of_layers * 2
    return PREPARATION_TIME

def elapsed_time_in_minutes(number_of_layers: int, elapsed_bake_time: int) -> int:
    """Calculate the elapsed cooking time

    Parameters:
        number_of_layers (int): The number of layers in the lasagna
        elapsed_bake_time (int): Time the lasagna has been baking in the oven
    Returns:
        int: The total time elapsed (in mins) preparing & baking

    This function takes 2 integers representing the number of lasagna layers and time already
    spent baking the lasagna. It calculates the total elapsed minutes spent cooking (preparing + baking)
    """
    total_time_elapsed = preparation_time_in_minutes(number_of_layers) + elapsed_bake_time
    return total_time_elapsed


# TODO (student): Remember to go back and add docstrings to all your functions
#  (you can copy and then alter the one from bake_time_remaining.)

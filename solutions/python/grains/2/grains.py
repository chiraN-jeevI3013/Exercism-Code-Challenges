"""This module calculates the grain count in a chessboard
"""

def square(number):
    """Calculates the number of grains in a particular square
    Params:
        number (int) - refers to the nth square
    Returns:
        int - the grain count on a particular nth square
    """
    # Raise error if number doesnt fit [1,64]
    if number < 1 or number > 64:
        raise ValueError("square must be between 1 and 64")

    return 2 ** (number-1)

def total():
    """Calculates the total count of grains from all the squares
    Params:
        None
    Returns:
        int - the total no. of grains in the chessboard
    """
    # Python can store an int as big as memory allows, so storing result as int is good
    total_number_of_grains = 0
    for nth_square in range (1, 65):
        total_number_of_grains += square(nth_square)
    return total_number_of_grains
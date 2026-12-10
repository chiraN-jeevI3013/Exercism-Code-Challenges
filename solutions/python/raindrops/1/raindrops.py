"""This module handles raindrops sounds.
"""

def convert(number):
    """This function returns the sounds of raindrops.

    Params:
        number (int) - the count of raindrops
    Returns
        str - Either the sounds of the raindrops according to rules of the number itself as a string
    """

    res = ""
    if number % 3 == 0:
        res += "Pling"
    if number % 5 == 0:
        res += "Plang"
    if number % 7 == 0:
        res += "Plong"

    if not res:
        return str(number)
    return res
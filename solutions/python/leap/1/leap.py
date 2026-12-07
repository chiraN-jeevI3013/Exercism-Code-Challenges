"""This module checks the leap year logic.
"""

def leap_year(year):
    """Checks if the given year is a leap year or not.

    Params:
        year (int) - the year to be checked
    Returns:
        bool - True if its a leap year, False if not
    
    For a year to be considered a leap year, it has to be divisible by 4,
    and not be divisible by 100, unless it is divisible by 400 too
    """

    return (year % 4 == 0) and (year % 100 != 0 or year % 400 == 0)

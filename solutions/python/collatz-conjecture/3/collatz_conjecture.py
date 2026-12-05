"""
Things I found out: 
-> ODD CHECK: number % 2 == 1 is True for both Positive AND Negative Odd numbers in Python
-> when applying the same logic for EVEN CHECK: number % 2 == 0, it is also True for both +ve & -ve numbers
    as -0 is same as just 0
-> Based on this I tried moving the +ve number & 0 check along with raise ValueError at the start before any
    main logic is even applied
"""

def steps(number):
    """ This function performs the Collatz Conjecture on a given number
    Params:
        number (int): the input number
    Result:
        int: the total steps taken to reach 1
    """
    
    # Checking if the number is postive or not
    if number <= 0:
        raise ValueError("Only positive integers are allowed")

    # Main logic for Collatz Conjecture
    num_of_steps = 0
    while number != 1:
        if number%2 == 0:
            number /= 2
        else:
            number = (number * 3) + 1
        num_of_steps += 1
    return num_of_steps

"""This module determines the response of a particular person.
"""

def response(hey_bob):
    """This function predicts what would be Bob's response.

    Params:
        hey_bob (str) - The sentence uttered to Bob by someone
    Returns:
        str - The standard response from Bob
    """

    response_from_bob = ""
    hey_bob = hey_bob.strip()

    # If its an empty string, return response right away
    if not hey_bob:
       return "Fine. Be that way!"

    # All valid strings from here
    if (hey_bob[-1] == "?") and (hey_bob.isupper()):
        return "Calm down, I know what I'm doing!"
    if hey_bob[-1] == "?":
        return "Sure."
    if hey_bob.isupper():
        return "Whoa, chill out!"
    
    return "Whatever."
    
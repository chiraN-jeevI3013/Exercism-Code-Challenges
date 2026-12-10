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

    empty_flag = not hey_bob
    question_flag = not empty_flag and hey_bob[-1] == "?"
    yell_flag = hey_bob.isupper()

    if question_flag and yell_flag:
        response_from_bob = "Calm down, I know what I'm doing!"
    elif question_flag:
        response_from_bob = "Sure."
    elif yell_flag:
        response_from_bob = "Whoa, chill out!"
    elif empty_flag:
        response_from_bob = "Fine. Be that way!"
    else:
        response_from_bob = "Whatever."

    return response_from_bob
    
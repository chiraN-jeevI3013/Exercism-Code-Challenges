"""This Module checks what kind of triangle based on the sides
"""

def _is_triangle(sides):
    """Verifies if the shape is a triangle at all.

    Params:
        sides (list) : has the length of sides of the triangle
    Returns:
        bool : True if the figure is a Triangle, False if not
    
    For a shape to be a triangle at all, all sides have to be of length > 0, 
    and the sum of the lengths of any two sides must be greater than or equal to 
    the length of the third side.

    shortest : shortest side of the triangle,
    middle : middle side of the triangle,
    longest : longest side of the triangle
    """

    if len(sides) != 3:
        raise ValueError("Input should have 3 values")

    shortest, middle, longest = sorted(sides)

    # After sorting, shortest <= middle <= longest. So middle is never bigger than longest.
    # Add 0 to something, and it stays the same. Add a negative, and it gets smaller
    # So if shortest is 0 or negative, shortest + middle is at most middle. That means shortest + middle > longest must be False
    return shortest + middle > longest

def equilateral(sides):
    """Checks if its an Equilateral triangle.

     Params:
            sides (list) : has the length of sides of the triangle
        Returns:
            bool : True if the figure is an Equilateral Triangle, False if not
    """

    return _is_triangle(sides) and len(set(sides)) == 1


def isosceles(sides):
    """Checks if its an Isoceles triangle.
    
        Params:
            sides (list) : has the length of sides of the triangle
        Returns:
            bool : True if the figure is an Isoceles Triangle, False if not
    """

    # An equilateral triangle is also an isoceles triangle
    # len(set(sides)) : 1 if equilateral, 2 if just isoceles. 
    # Cannot be any value other than 1 or 2 since we already have a check for it in '_is_triangle'
    return _is_triangle(sides) and len(set(sides)) <= 2

def scalene(sides):
    """Checks if its an Scalene triangle.

    Params:
        sides (list) : has the length of sides of the triangle
    Returns:
        bool : True if the figure is an Scalene Triangle, False if not
    """
    
    return _is_triangle(sides) and len(set(sides)) == 3
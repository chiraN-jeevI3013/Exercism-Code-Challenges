"""This Module checks what kind of triangle based on the sides
"""

def _is_triangle(shortest, middle, longest):
    """Verifies if the shape is a triangle at all. Sides must be passed in ascending order.

    Params:
        shortest : shortest side of the triangle,
        middle : middle side of the triangle,
        longest : longest side of the triangle
    Returns:
        bool : True if the figure is a Triangle, False if not
    
    For a shape to be a triangle at all, all sides have to be of length > 0, 
    and the sum of the lengths of any two sides must be greater than or equal to 
    the length of the third side.
    """

    # return False if (shortest <= 0) or (shortest + middle < longest) else True
    # Different way of returning a boolean
    return (shortest > 0) and (shortest + middle >= longest)

def equilateral(sides):
    """Checks if its an Equilateral triangle.

     Params:
            sides (list) : has the length of sides of the triangle
        Returns:
            bool : True if the figure is an Equilateral Triangle, False if not
    """

    if len(sides) != 3:
        raise ValueError("Input should have 3 values")

    sorted_sides = sorted(sides)
    shortest, middle, longest = sorted_sides

    return _is_triangle(shortest, middle, longest) and (shortest == middle == longest)


def isosceles(sides):
    """Checks if its an Isoceles triangle.
    
        Params:
            sides (list) : has the length of sides of the triangle
        Returns:
            bool : True if the figure is an Isoceles Triangle, False if not
    """

    if len(sides) != 3:
        raise ValueError("Input should have 3 values")
    
    sorted_sides = sorted(sides)
    shortest, middle, longest = sorted_sides

    return _is_triangle(shortest, middle, longest) and (shortest == middle or middle == longest)


def scalene(sides):
    """Checks if its an Scalene triangle.

    Params:
        sides (list) : has the length of sides of the triangle
    Returns:
        bool : True if the figure is an Scalene Triangle, False if not
    """

    if len(sides) != 3:
        raise ValueError("Input should have 3 values")

    sorted_sides = sorted(sides)
    shortest, middle, longest = sorted_sides
    
    return _is_triangle(shortest, middle, longest) and (shortest != middle != longest)

def is_equal(a, b):
    # Check if a is equal to b.
    if a == b:



def is_greater(a, b):
    # Check if a is greater than b.
    if a > b:



def is_less(a, b):
    # Check if a is less than b.
    if a < b:


def is_between(value, lower, upper):
    # Check if value is between lower and upper, including both ends.
    if lower <= value <= upper:
        print(True)
    else:
        print(False)


def compare(a, b):
    # Return whether a is less than, equal to, or greater than b.
    return a<=b


def are_all_equal(values):
    # Check if all values are the same.
    pass


def max_of_three(a, b, c):
    # Return the largest of the three values.
    if a>= b and a>=c:
        res = a
    elif b >= a and b >= c:
        res = b
    else:
        res= c
    print(res)
    

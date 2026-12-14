class Comparator:
    def is_equal(self, a, b):
        # Check if a is equal to b.
        return a == b

    def is_greater(self, a, b):
        # Check if a is greater than b.
        return a > b

    def is_less(self, a, b):
        # Check if a is less than b.
        return a < b

    def is_between(self, value, lower, upper):
        # Check if value is between lower and upper, including both ends.
        return lower <= value <= upper

    def compare(self, a, b):
        # Return whether a is less than, equal to, or greater than b.
        if a<b:
            return "less"
        elif a==b:
            return "equal"
        else:
            return "greater"
        

    def are_all_equal(self, values):
        # Check if all values are the same.
        if not values:
            return True

        first = values[0]
        for item in values:
            if item != first:
                return False

        return True

    def max_of_three(self, a, b, c):
        # Return the largest of the three values.
        if a >= b and a >= c:
            return a
        elif b >= a and b >= c:
            return b
        return c

# Q6. Utility class (5 min)
# Create a MathUtils class containing three static methods:
# - is_even(number)
# - square(number)
# - maximum(a, b)
# Call each method without creating an object.

class utility:

    def __init__(self):
        pass

    @staticmethod
    def is_even(number):

        return number % 2 == 0

    @staticmethod
    def square(number):
        print(number**2)

    @staticmethod
    def maximum(a, b):

        if a==b:
            print("Both are Equal")
        elif a>b:
            print(a)
        else:
            print(b)


utility.is_even(7)

utility.square(8)

utility.maximum(5,6)

utility.maximum(6,6)

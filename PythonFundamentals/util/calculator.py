import numbers


def add_num(a, b):
    #add two numbers and return the result
    print("Adding numbers:", a, "+", b)
    return a + b  
 
def divide_num(a, b):
    #divide two numbers and return the result
    print("Dividing numbers:", a, "/", b)
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b
def subtract_num(a, b):
    print("Subtracting numbers:", a, "-", b)
    return a-b
<<<<<<< HEAD

def power(a, b):
    print("Raising number:", a, "to the power of", b)
    return a ** b
=======
>>>>>>> feature/calculator-substract
def multiply_num(a, b):
    print("Multiplying numbers:", a, "*", b)
    return a * b   
>>>>>>> feature/calculator-multiply

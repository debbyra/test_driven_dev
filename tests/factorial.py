# Deborah Nanyanzi only: [I had no way of connecting to my colleagues for pairing. I lost my phone!!]

def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    
    result = 1
    for i in range(1, n + 1):   # loop from 1 up to n
        result *= i             # multiply result by each number
    return result

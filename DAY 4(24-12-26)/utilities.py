import math

def is_even(num):
    if num % 2 == 0:
        return True
    return False

def is_prime(num):
    if num <= 1:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False

    
    for i in range(3, int(math.isqrt(num)) + 1, 2):
        if num % i == 0:
            return False

    return True

def factorial(num):
    if num < 0:
        return "Factorial is not defined for negative numbers."
    
    result = 1
    for i in range(1, num + 1):
        result *= i
    return result

def reverse_string(text):
    rev_text = text[::-1]
    return rev_text



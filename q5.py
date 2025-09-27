#!/usr/bin/env python
# coding: utf-8

# In[1]:


def check_divisibility(num, divisor):
    """
    Task 1
    - Create a function to check if the number (num) is divisible by another number (divisor).
    - Both num and divisor must be numeric.
    - Return True if num is divisible by divisor, False otherwise.
    """
    try:
        # Check for cases where either or both inputs are not numeric and raise Type Error if so 
        if not isinstance(num,(int,float)) or not isinstance(divisor,(int,float)):
            raise TypeError('Both inputs must be numeric')
        # Check divisibility using modulo operator and return boolean True or False
        return num % divisor == 0
    
    except ZeroDivisionError: # Print error message if divisor = 0
        print('Error: Division by zero is undefined')
        return None
    
    except TypeError as e: # Print error message if Type Error is found
        print(f'Error:{e}')
        return None

# Task 2
# Invoke the function "check_divisibility" using the following scenarios:
# - 10, 2
# - 7, 3
print(check_divisibility(10,2))
print(check_divisibility(7,3))

# Additional test cases to validate "try-except" error-handling block
print(check_divisibility(10,0)) # To catch divisor = 0 scenario
print(check_divisibility(100,'plus')) # To catch non-numeric divisor input scenario
print(check_divisibility('hello',5)) # To catch non-numeric numerator scenario
print(check_divisibility('hello','python')) # To catch both non-numeric numerator and divisor scenario


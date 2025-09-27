#!/usr/bin/env python
# coding: utf-8

# In[1]:


def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """
    try:
        if not isinstance(s,str): # Check for cases where input is not a string and raise Type Error if so
            raise TypeError('Input must be a string')
        else:
            return s[::-1] # Reverse the string with negative indexing
    
    except TypeError as e: # Print the error message if Type Error is detected
        print(f'Error: {e}')
        return None
    
# Task 2
# Invoke the function "string_reverse" using the following scenarios:
# - "Hello World"
# - "Python"
print(string_reverse("Hello World"))
print(string_reverse("Python"))

# Additional test cases to validate the "try-except" error-handling block
print(string_reverse(12345)) # Input is erroneously entered as a number


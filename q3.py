#!/usr/bin/env python
# coding: utf-8

# In[1]:


def update_dictionary(dct, key, value):
    """
    Task 1
    - Create a function that updates a dictionary (dct) with a new key-value pair.
    - If the key already exists in dct, print the original value, then update its value.
    - Return the updated dictionary.
    """
    try:
        if not isinstance(dct,dict): # Check for cases where input is not a dictionary and raise Type Error if so
            raise TypeError('Input must be a dictionary')
        else:
            # Check if key is in dct, and print original value, update and return updated dictionary as output
            if key in dct: 
                print(f'Original value: {dct[key]}')
            else:
            # Print a message to inform that the key doesn't exist in original dictionary    
                print(f"{key} doesn't exist in original dictionary but will be inserted.")
            # Update and return the updated dictionary    
            dct[key] = value
            return dct
    
    except TypeError as e: # Print the error message if Type Error is detected
        print(f'Error: {e}')
        return None

# Task 2
# Invoke the function "update_dictionary" using the following scenarios:
# - {}, "name", "Alice"
# - {"age": 25}, "age", 26

print(update_dictionary({},"name","Alice"))
print(update_dictionary({"age":25},"age",26))

# Additional test cases to validate the "try-except" error-handling block
print(update_dictionary([],"name","Alice")) # dct is erroneously entered as an empty list
print(update_dictionary(("age",25),"age",26)) # dct is erroneously entered as a tuple


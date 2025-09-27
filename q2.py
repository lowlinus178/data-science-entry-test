#!/usr/bin/env python
# coding: utf-8

# In[1]:


def find_and_replace(lst, find_val, replace_val):
    """
    Task 1
    - Create a function that searches for all occurrences of a value (find_val) in a given list (lst) and replaces them with another value (replace_val).
    - lst must be a list.
    - Return the modified list.
    """
    try:
        if not isinstance(lst,list): # Check for cases where input is not a list and raise Type Error if so
            raise TypeError('Input must be a list')    
        return [replace_val if i==find_val else i for i in lst] # List comprehension to replace any occurrences with replacement value inplace
    
    except TypeError as e:
        print(f'Error: {e}') # Print the error message if Type Error is detected
        return None    

# Task 2
# Invoke the function "find_and_replace" using the following scenarios:
# - [1, 2, 3, 4, 2, 2], 2, 5
# - ["apple", "banana", "apple"], "apple", "orange"

print(find_and_replace([1,2,3,4,2,2],2,5))
print(find_and_replace(["apple","banana","apple"],"apple","orange"))

print(find_and_replace("lst is a string","string","list")) # Additional test case to validate the "try-except" error-handling block


#!/usr/bin/env python
# coding: utf-8

# In[1]:


def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
    if isinstance(x,(int,float)) and isinstance(y,(int,float)):  # if conditional statement to verify both x and y are numeric
        x,y = y,x # swap x,y if both x and y are verified to be numeric
        return x,y # return the swapped values
    else:
        return -1 # return -1 if both x and y are non-numeric
    
# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17

print(swap("Apple",10))
print(swap(9,17))


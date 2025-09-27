#!/usr/bin/env python
# coding: utf-8

# In[1]:


def find_first_negative(lst):
    """
    Task 1
    - Create a function that finds the first negative number in a list (lst).
    - Return the first negative number if found, otherwise return "No negatives".
    - Use a while loop to implement this.
    """
    try:
            # Check for cases where the input is not a list and raise Type Error if so
            if not isinstance(lst,list):
                raise TypeError('Input is not a list')

            i = 0 # Initialise the iterator
            # Set up the while loop sequence
            while i < len(lst):
                item = lst[i]

                if isinstance(item, list):
                    output = find_first_negative(item) # Check if item is a nested sublist and invoke the function recursively
                    if isinstance(output,(int,float)) and output < 0: # Validate numeric data type before returning the negative value
                        return output

                elif isinstance(item,(int,float)): # Validate item is numeric data type before returning the negative value where it is not a nested sublist
                    if item < 0:
                        return item

                else:
                    raise ValueError(f'Invalid item type: {item}') # Raise Value Error if item is non-numeric

                i += 1 # Iterate to next item

            return 'No negatives' # Return message if while loop does not find any negative values 

    except (TypeError, ValueError) as e:
                print(f'Error: {e}') # Print if any Type or Value Errors are detected while running the while loop sequence
            
# Task 2
# Invoke the function "find_first_negative" using the following scenario:
# - [3, 5, -1, 7, -2, 8]
# - [2, 10, 7, 0]
print(find_first_negative([3,5,-1,7,-2,8]))
print(find_first_negative([2,10,7,0]))

# Additional test cases to validate "try-except" error-handling block
print(find_first_negative([3,[5,-3],7,-7,-2,8])) # Input contains a nested sub-list with negative value
print(find_first_negative([3,5,[5,3],7,-7,-2,8])) # Input contains a nested sub-list with no negative value
print(find_first_negative([3,5,['oops',3],7,-7,-2,8])) # Input contains a nested sub-list with non-numeric item
print(find_first_negative((3,5,-1,7,-2,8))) # Input is erroneously entered as a tuple
print(find_first_negative([3,5,'haha',7,-2,8])) # Input list contains non-numeric item            


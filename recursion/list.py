# This file is: recursion/list.py
# The comments below explain the purpose of each section or statement.
# Define the print_list function with the behavior implemented below.
def print_list(list,i):
    # Run the block below only when this condition is true.
    if i == len(list):
        # Exit this function without returning a value.
        return
    # Display the value or message to the console.
    print(list[i])
    # Execute this statement as part of the surrounding logic.
    print_list(list,i+1)

# Execute this statement as part of the surrounding logic.
print_list([1,2,3,4,5],0)
    

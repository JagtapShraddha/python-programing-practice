# This file is: recursion/range.py
# The comments below explain the purpose of each section or statement.
# Define the range function with the behavior implemented below.
def range(n):
    # Run the block below only when this condition is true.
    if n == 1:
        # Display the value or message to the console.
        print(n)
        # Exit this function without returning a value.
        return
    # Run this block when all preceding conditions were false.
    else:
        # Display the value or message to the console.
        print(n)
        
        # Execute this statement as part of the surrounding logic.
        range(n-1)

# Display the value or message to the console.
print(range(10))

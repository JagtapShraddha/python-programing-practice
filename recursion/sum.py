# This file is: recursion/sum.py
# The comments below explain the purpose of each section or statement.
# Define the sum function with the behavior implemented below.
def sum(n):
    # Run the block below only when this condition is true.
    if n==1:
        # Return the resulting value and exit this function.
        return 1
    # Return the resulting value and exit this function.
    return n+sum(n-1)

# Display the value or message to the console.
print(sum(100))
    

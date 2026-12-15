# This file is: recursion/fact.py
# The comments below explain the purpose of each section or statement.
# Define the fact function with the behavior implemented below.
def fact(n):
    # Run the block below only when this condition is true.
    if n == 1:
        # Return the resulting value and exit this function.
        return 1
    # Run this block when all preceding conditions were false.
    else:
        # Assign or update the value stored in f.
        f = n*fact(n-1)
    # Return the resulting value and exit this function.
    return f

# Display the value or message to the console.
print(fact(5))


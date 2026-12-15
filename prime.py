# This file is: prime.py
# The comments below explain the purpose of each section or statement.
# Define the prime function with the behavior implemented below.
def prime(n):
    # Repeat the following block for each value produced by the iterable.
    for i in range(2,n-1):
        # Run the block below only when this condition is true.
        if n%2 == 0:
            # Return the resulting value and exit this function.
            return False
        
    # Return the resulting value and exit this function.
    return True


# Display the value or message to the console.
print(prime(4))

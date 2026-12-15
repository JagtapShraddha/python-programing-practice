# This file is: reverse.py
# The comments below explain the purpose of each section or statement.
# Define the reverse function with the behavior implemented below.
def reverse(n):
    # Assign or update the value stored in rev.
    rev = 0
    # Repeat the following block while this condition remains true.
    while n > 0:
        # Assign or update the value stored in rem.
        rem = n%10
        # Assign or update the value stored in rev.
        rev = rev*10 + rem
        # Assign or update the value stored in n.
        n //= 10
    # Return the resulting value and exit this function.
    return rev


# Display the value or message to the console.
print(reverse(1234))

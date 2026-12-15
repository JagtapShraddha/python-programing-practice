# This file is: count_digit.py
# The comments below explain the purpose of each section or statement.
# Define the count function with the behavior implemented below.
def count(n):
    # Assign or update the value stored in counter.
    counter = 0
    # Repeat the following block while this condition remains true.
    while n>0:
        # Assign or update the value stored in n.
        n = n//10
        # Assign or update the value stored in counter.
        counter +=1
    # Return the resulting value and exit this function.
    return counter


# Display the value or message to the console.
print(count(0))

# Define the sum function with the behavior implemented below.
def sum(n):
    # Assign or update the value stored in sum.
    sum = 0
    # Repeat the following block while this condition remains true.
    while n>0:

        # Assign or update the value stored in sum.
        sum = sum+n%10
        # Assign or update the value stored in n.
        n=n//10
    # Return the resulting value and exit this function.
    return sum

# Display the value or message to the console.
print(sum(100))
        

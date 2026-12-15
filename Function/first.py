# This file is: Function/first.py
# The comments below explain the purpose of each section or statement.
# Define the prod function with the behavior implemented below.
def prod(a=1,b=2):
    # Return the resulting value and exit this function.
    return a*b

# Display the value or message to the console.
print(prod(10))

# Define the len function with the behavior implemented below.
def len(list):
    # Assign or update the value stored in count.
    count = 0
    # Repeat the following block for each value produced by the iterable.
    for i in list:
        # Assign or update the value stored in count.
        count+=1
    # Return the resulting value and exit this function.
    return count

# Display the value or message to the console.
print(len([1,2,3,4,5]))

# Define the pr function with the behavior implemented below.
def pr(list):
    # Repeat the following block for each value produced by the iterable.
    for i in list:
        # Display the value or message to the console.
        print(i,end= " ")

# Execute this statement as part of the surrounding logic.
pr([1,2,3,4,4,5])

# Define the fact function with the behavior implemented below.
def fact(n):
    # Assign or update the value stored in fact.
    fact = 1
    # Repeat the following block for each value produced by the iterable.
    for i in range(1,n+1):
        # Assign or update the value stored in fact.
        fact = fact*i
    # Return the resulting value and exit this function.
    return fact

# Display the value or message to the console.
print(fact(5))
# Display the value or message to the console.
print("hello")

# Define the evod function with the behavior implemented below.
def evod(n):
    # Run the block below only when this condition is true.
    if n%2 == 0:
        # Return the resulting value and exit this function.
        return "even"
    # Run this block when all preceding conditions were false.
    else:
        # Return the resulting value and exit this function.
        return "odd"
    
# Display the value or message to the console.
print(evod(9))

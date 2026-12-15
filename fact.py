# This file is: fact.py
# The comments below explain the purpose of each section or statement.
# Define the fact function with the behavior implemented below.
def fact(n):
    # Repeat the following block for each value produced by the iterable.
    for i in range(n):
       # Assign or update the value stored in f.
       f=1
       # Repeat the following block while this condition remains true.
       while i>0:
           # Assign or update the value stored in f.
           f = f*i
           # Assign or update the value stored in i.
           i-=1
       # Display the value or message to the console.
       print(f)

# Execute this statement as part of the surrounding logic.
fact(5)

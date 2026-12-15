# This file is: if_elif.py
# The comments below explain the purpose of each section or statement.
# Define the is_even function with the behavior implemented below.
def is_even(a):
    # Assign or update the value stored in s.
    s = a % 2
    # Run the block below only when this condition is true.
    if (s == 0):
        # Display the value or message to the console.
        print(a," is even")
    # Run this block when all preceding conditions were false.
    else:
        # Display the value or message to the console.
        print(a,"is odd")

# Define the gretest function with the behavior implemented below.
def gretest(a,b,c):
    # Run the block below only when this condition is true.
    if a>b:
        # Run the block below only when this condition is true.
        if a>c:
            # Return the resulting value and exit this function.
            return a
        # Run this block when all preceding conditions were false.
        else:
            # Return the resulting value and exit this function.
            return c
    # Check this alternative condition if earlier conditions were false.
    elif b>c:
         # Return the resulting value and exit this function.
         return b
    # Run this block when all preceding conditions were false.
    else:
        # Return the resulting value and exit this function.
        return c
    
# Define the multiple function with the behavior implemented below.
def multiple(n):
    # Run the block below only when this condition is true.
    if n%7 == 0:
        # Display the value or message to the console.
        print(n,"is multiple of 7")
    # Run this block when all preceding conditions were false.
    else:
        # Display the value or message to the console.
        print(n,"is not multiple of 7")

# Define the greater function with the behavior implemented below.
def greater(a,b,c,d):
   # Assign or update the value stored in max.
   max = a
   # Run the block below only when this condition is true.
   if a>max:
       # Assign or update the value stored in max.
       max = a
   # Run the block below only when this condition is true.
   if c> max:
       # Assign or update the value stored in max.
       max= c
   # Run the block below only when this condition is true.
   if d> max:
       # Assign or update the value stored in max.
       max= d
   # Return the resulting value and exit this function.
   return max

    
           
    

# Assign or update the value stored in a.
a = int(input("Enter a number "))
# Assign or update the value stored in b.
b = int(input("Enter a number "))
# Assign or update the value stored in c.
c = int(input("Enter a number "))
# Assign or update the value stored in d.
d = int(input("Enter a  number"))
# Display the value or message to the console.
print(greater(a,b,c,d))

# n = int(input("Enter a number"))
# print(multiple(n))




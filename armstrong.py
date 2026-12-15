# This file is: armstrong.py
# The comments below explain the purpose of each section or statement.
# Define the armstrong function with the behavior implemented below.
def armstrong(n):
    # Assign or update the value stored in no.
    no = n
    # Assign or update the value stored in count.
    count = 0
    # Repeat the following block while this condition remains true.
    while no > 0:
        # Assign or update the value stored in no.
        no //=10
        # Assign or update the value stored in count.
        count+=1
        # Display the value or message to the console.
        print(count)

    # Assign or update the value stored in no.
    no = n
    # Assign or update the value stored in sum.
    sum = 0
    # Repeat the following block while this condition remains true.
    while no>0:
        # Assign or update the value stored in sum.
        sum = sum + ((no%10)**count)
        # Assign or update the value stored in no.
        no = no//10
        # Display the value or message to the console.
        print(sum)

    # Run the block below only when this condition is true.
    if sum == n:
        # Display the value or message to the console.
        print("Number is armstrong")
    # Run this block when all preceding conditions were false.
    else:
        # Display the value or message to the console.
        print("Number is not armstrong") 


# Execute this statement as part of the surrounding logic.
armstrong(1634)

# This file is: table.py
# The comments below explain the purpose of each section or statement.
# def table(n):
#     i = 1
#     while i<=10:
#         print(i*n)
#         i+=1



# Define the table function with the behavior implemented below.
def table(n,i):
    # Run the block below only when this condition is true.
    if i!=11:
        # Display the value or message to the console.
        print(n*i)
        # Execute this statement as part of the surrounding logic.
        table(n,i+1)
    # Run this block when all preceding conditions were false.
    else:
        # Exit this function without returning a value.
        return

# Execute this statement as part of the surrounding logic.
table(7,1)

# This file is: fibbo.py
# The comments below explain the purpose of each section or statement.
# Define the fibbo function with the behavior implemented below.
def fibbo(n):
    # Assign or update the value stored in t1.
    t1=0
    # Assign or update the value stored in t2.
    t2=1
    # Repeat the following block for each value produced by the iterable.
    for i in range(1,n):
        # Assign or update the value stored in sum.
        sum=t1+t2
        # Display the value or message to the console.
        print(sum)
        # Assign or update the value stored in t1.
        t1=t2
        # Assign or update the value stored in t2.
        t2=sum


# Execute this statement as part of the surrounding logic.
fibbo(10)

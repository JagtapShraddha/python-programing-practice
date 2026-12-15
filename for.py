# This file is: for.py
# The comments below explain the purpose of each section or statement.
# Assign or update the value stored in seq.
seq = range(5)


# Repeat the following block for each value produced by the iterable.
for i in range(0,100,2):
    # Display the value or message to the console.
    print(i)


# Repeat the following block for each value produced by the iterable.
for i in range(1,100):
    # Display the value or message to the console.
    print(i)

# Repeat the following block for each value produced by the iterable.
for  i in range(100,1,-1):
    # Display the value or message to the console.
    print(i)

# Repeat the following block for each value produced by the iterable.
for i in range(5):
    # This intentionally empty block does nothing.
    pass

# Display the value or message to the console.
print("some work")

# Assign or update the value stored in n.
n = int(input("Enter number"))

# Assign or update the value stored in sum.
sum = 0
# Repeat the following block for each value produced by the iterable.
for i in range(n):
    # Assign or update the value stored in sum.
    sum = sum+i

# Display the value or message to the console.
print(sum)

